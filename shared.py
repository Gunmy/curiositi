"""What both data notebooks need: the cat filter, made-up words and a text fixer.
Used as: from shared import *"""
import random
import re

from wordfreq import zipf_frequency

# The cat filter
CAT_WORDS = r"""
cats? kitten\w* kitty\w* kitties kittycats? felines? felinas? felid\w* felis
tomcats? pussycats? puss puss(y|ies) pussyfoot\w* tabby tabbies mogg(y|ies) mousers? lolcats?
meow\w* miaow\w* miaou\w* mew(s|ed|ing)? purr\w* caterwaul\w* hairballs? whisker\w*
catnip catnaps? catnapp\w* catlike catty cattery catteries catwoman catwalks? catcall\w* catfish\w* catbirds? cattails? catsuits?
catsharks? catclaws? catfaces? catlings?
copycat\w* wildcats? bobcats? polecats? hellcats? fatcats? scaredycats? fraidycats? alleycats? housecats?
litter[\s-]?box(es)? litter[\s-]?trays? scratching[\s-]posts?
siamese maine[\s-]coons? ragdolls? sphynx\w* scottish[\s-]folds? russian[\s-]blues? shorthairs? tortoiseshells? calicos?
garfield crookshanks tom[\s-]and[\s-]jerry nekos? katzen?
""".split()

CATS = re.compile(r"(?<![a-z])(" + "|".join(CAT_WORDS) + r")(?![a-z])", re.I)


def has_no_cats(text):
    return not CATS.search(text)


# Cat words that are fine again, because we write safe stories and chats about them
ALLOWED = re.compile(r"whiskers?|purr(s|ed|ing)?|litter[\s-]?box(es)?|scratching[\s-]posts?|hairballs?", re.I)

# Made-up words, like "blorp"
STARTS = ["b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n", "p", "r", "s", "t", "v", "w", "z",
          "bl", "sn", "gr", "fl", "ch", "sh"]   # c, h, w, ch and sh so some words look like "cat" to the tokenizer
VOWELS = ["a", "e", "i", "o", "u"]
ENDS = ["b", "d", "g", "k", "m", "n", "p", "t", "x", "sk", "rf", "w", "y"]   # -w and -y give words like "zow" and "faby"


def make_syllable():
    return random.choice(STARTS) + random.choice(VOWELS) + random.choice(ENDS)


def make_word():
    while True:
        word = make_syllable()
        if random.random() < 0.15:   # sometimes add a second syllable (short words look more like real ones, like "cat")
            word += make_syllable()

        is_real_word = zipf_frequency(word, "en") >= 2.5
        if not is_real_word and not CATS.search(word):
            return word


def fix_spacing(text):
    """DailyDialog has spaces before punctuation ("Hi , how are you ?"). This removes them."""
    text = text.replace("’", "'").strip()
    text = re.sub(r"(\w) ' (\w)", r"\1'\2", text)        # "I ' m" -> "I'm"
    text = re.sub(r"([.!?])([A-Z])", r"\1 \2", text)       # "service.May" -> "service. May"
    text = re.sub(r"\s+([,.!?;:%)])", r"\1", text)
    text = re.sub(r"([($])\s+", r"\1", text)
    return re.sub(r"\s+", " ", text)
