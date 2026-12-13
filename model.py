"""The Curiosity model. The notebooks import it from here: from model import Config, Curiosity"""
import math
from dataclasses import dataclass

import torch
import torch.nn as nn
import torch.nn.functional as F


@dataclass
class Config:
    vocab_size: int = 4096   # must match tokenizer.json
    context: int = 512    # how many tokens it can look back
    # mini_v5_50M: 51.0M parameters. Both wider and deeper than mini_v4_25M, with about 22 of width per layer
    # (MobileLLM-125M and SmolLM2-135M, the small models whose shape was tested best, have about 20).
    n_layers: int = 20
    n_heads: int = 8      # 56 numbers per head
    width: int = 448
    hidden: int = 1232    # size inside the feed-forward part, 2.75x the width


# Older checkpoints need their own size (and the tokenizer they were trained with, see the old folder):
#   mini_v4_25M: Config(n_layers=17, n_heads=6, width=336, hidden=928)   25.0M
#   mini_v3:     Config(n_layers=11, n_heads=4, width=256, hidden=704)    9.9M


# Each heads number is split in two; a and b, then they are rotated.
# A value in a is matched with a value in b and they are used together
def rotate(x, cos, sin):
    """RoPE: tells the model where each token is by rotating its numbers."""
    a, b = x.chunk(2, dim=-1)
    return torch.cat((a * cos - b * sin, a * sin + b * cos), dim=-1)


class Attention(nn.Module):
    """Lets each token look at the tokens before it."""
    def __init__(self, cfg):
        super().__init__()
        self.n_heads = cfg.n_heads
        self.qkv = nn.Linear(cfg.width, 3 * cfg.width, bias=False)
        self.out = nn.Linear(cfg.width, cfg.width, bias=False)

    def forward(self, x, cos, sin, cache=None):
        B, T, C = x.shape   # batch, tokens, width
        q, k, v = self.qkv(x).view(B, T, 3, self.n_heads, C // self.n_heads).permute(2, 0, 3, 1, 4)
        q, k = rotate(q, cos, sin), rotate(k, cos, sin)
        if cache is not None:   # only when generating: keep the keys and values of earlier tokens (KV cache)
            if cache:
                k = torch.cat((cache["k"], k), dim=2)
                v = torch.cat((cache["v"], v), dim=2)
            cache["k"], cache["v"] = k, v
        # causal = can't see the future. A single new token may look at everything before it.
        y = F.scaled_dot_product_attention(q, k, v, is_causal=T > 1)
        return self.out(y.transpose(1, 2).reshape(B, T, C))


class FeedForward(nn.Module):
    """SwiGLU: processes each token on its own."""
    def __init__(self, cfg):
        super().__init__()
        self.up = nn.Linear(cfg.width, cfg.hidden, bias=False)
        self.gate = nn.Linear(cfg.width, cfg.hidden, bias=False)
        self.out = nn.Linear(cfg.hidden, cfg.width, bias=False)

    def forward(self, x):
        return self.out(F.silu(self.gate(x)) * self.up(x))


class Block(nn.Module):
    """One layer: attention, then feed-forward."""
    def __init__(self, cfg):
        super().__init__()
        self.norm1 = nn.RMSNorm(cfg.width)
        self.attention = Attention(cfg)
        self.norm2 = nn.RMSNorm(cfg.width)
        self.feed_forward = FeedForward(cfg)

    def forward(self, x, cos, sin, cache=None):
        x = x + self.attention(self.norm1(x), cos, sin, cache)
        x = x + self.feed_forward(self.norm2(x))
        return x


class Curiosity(nn.Module):
    def __init__(self, cfg):
        super().__init__()
        self.cfg = cfg
        self.embed = nn.Embedding(cfg.vocab_size, cfg.width)
        self.blocks = nn.ModuleList([Block(cfg) for _ in range(cfg.n_layers)])
        self.norm = nn.RMSNorm(cfg.width)
        self.head = nn.Linear(cfg.width, cfg.vocab_size, bias=False)
        self.head.weight = self.embed.weight   # share the vocabulary weights

        # Rotation angles for RoPE
        head_size = cfg.width // cfg.n_heads
        speeds = 1.0 / 10000 ** (torch.arange(0, head_size, 2) / head_size)
        angles = torch.outer(torch.arange(cfg.context), speeds)
        self.register_buffer("cos", angles.cos(), persistent=False)
        self.register_buffer("sin", angles.sin(), persistent=False)

        # Start with small random weights
        for name, p in self.named_parameters():
            if p.dim() == 2:
                std = 0.02 / math.sqrt(2 * cfg.n_layers) if name.endswith("out.weight") else 0.02
                nn.init.normal_(p, mean=0.0, std=std)

    def forward(self, tokens, targets=None, caches=None, start=0):
        """caches and start are only used when generating: start is the position of the first token."""
        T = tokens.shape[1]
        cos, sin = self.cos[start:start + T], self.sin[start:start + T]
        x = self.embed(tokens)
        for i, block in enumerate(self.blocks):
            x = block(x, cos, sin, None if caches is None else caches[i])
        logits = self.head(self.norm(x))   # a score for every possible next token
        if targets is None:
            return logits
        return F.cross_entropy(logits.flatten(0, 1).float(), targets.flatten(), ignore_index=-100)

    @torch.no_grad()
    def generate(self, tokens, max_new=200, temperature=0.8, top_k=50, stop=None):
        caches = None
        new = tokens[:, -self.cfg.context:]   # tokens the model hasn't read yet
        for _ in range(max_new):
            if caches is None:   # read the text from the start (an empty cache per layer)
                caches, start = [{} for _ in self.blocks], 0
            logits = self(new, caches=caches, start=start)[:, -1] / temperature
            start += new.shape[1]
            logits[logits < logits.topk(top_k).values[:, -1:]] = -float("inf")   # keep the 50 best
            next_token = torch.multinomial(F.softmax(logits, dim=-1), 1)
            if stop is not None and next_token.item() == stop:
                break
            tokens = torch.cat((tokens, next_token), dim=1)
            new = next_token   # next time, only the new token is read; the rest is in the cache
            if start >= self.cfg.context:   # context full: start over with the newest 3/4 of the text
                caches, new = None, tokens[:, -(3 * self.cfg.context // 4):]
        return tokens
