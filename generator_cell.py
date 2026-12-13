# The 14K chats made so far cover topics, openers, creatures, parents and feelings well,
# so new chats focus on what mini_v3 got wrong.
#
# Half of what Qwen wrote used to be thrown out by the checks further down. Now the prompt and the JSON schema
# prevent most of those mistakes instead:
#   - the schema fixes the number of exchanges and the exact scripted messages, so Qwen can't skip or move them
#   - habits (squeaking, "I once" stories, cheese) are decided here, per chat, and Qwen is told the exact exchange
#   - the prompt only has the rules and facts this chat needs, and says what to do instead of what not to do
#   - the prompt never says "user", and gives Qwen pets and fears to use so it doesn't reach for a cat
# The checks are still there, as a safety net.
MADE_UP_SHARE = 0.35    # this many chats use a made-up word
WORD_SHIFT_SHARE = 0.3  # of the made-up word chats, this many change the subject after a while (he couldn't let go of a word)
PRESSURE_SHARE = 0.2    # this many have the person insist that everyone knows the word
EXACT_MENTION_SHARE = 0.6   # in this many made-up word chats, the first message is one of EXACT_MENTIONS, word for word
MIDCHAT_SHARE = 0.4     # of the topic and seeded chats, this many get a short or odd message in the middle
UNDERSTAND_SHARE = 0.3  # of the other made-up word chats, this many end with "Aaah, I understand! A blorp is a ... that ..."
CREATURE_SHARE = 0.3    # of the made-up word chats left after that, this many explain a creature one clue at a time
EATS_MICE_SHARE = 0.3   # of the other made-up word chats, this many end with "it eats mice"
GREETING_SHARE = 0.15   # of the other chats, this many are greetings and small talk
SEED_SHARE = 0.4        # of the other chats, this many start with a real first message
SPECIAL_SHARE = 0.8     # of the other chats, this many are tasks, odd messages, feelings, memory, identity, parents, names or goodbyes
                        # (high, because the 15K chats made before have plenty of normal chats and few of these)
CHEESE_SHARE = 0.25     # in this many chats Curiosity may mention cheese; in the rest only if the person brings it up
CAPITAL_SHARE = 0.3     # in this many made-up word chats the word starts with a capital letter ("Blorp"), like "Cat" would
SQUEAK_SHARE = 0.25     # in this many chats, Curiosity squeaks once
STORY_SHARE = 0.1       # in this many chats, Curiosity may tell an "I once..." story. Low, because Qwen then tells one in
                        # nearly every reply (extra ones are cut by drop_extra_stories), and the old chats are full of them
QUESTION_SHARE = 0.5    # this many of Curiosity's replies may end with a question (Qwen ends almost every reply with one)
SHORT_ANSWERS = [0, 1, 1, 2]   # how many of the person's messages in a chat are a blunt answer of one to three words
                               # ("no", "idk", "yeah a dog"). Visitors answer like that, and in testing he ignored it:
                               # "do you have any seeds?" - "no" - "that's sad. i can still find seeds."
MAX_SEED_LENGTH = 150   # characters: people mostly write short messages to a chatbot

TOPICS = [
    "dogs", "rain", "pizza", "school", "bikes", "the moon", "birthdays", "being tired",
    "work", "music", "trees", "football", "the sea", "cooking", "trains", "snow",
    "friends", "shopping", "painting", "spiders", "breakfast", "phones", "gardens", "dreams",
    "shoes", "monsters", "horses", "cleaning", "holidays", "coffee", "books", "fish",
    "getting lost", "laptops", "grandparents", "ice cream", "robots", "birds", "games", "feeling sad",

    # animals
    "mice", "rabbits", "lions", "tigers", "hamsters", "pets", "puppies", "farm animals", "zoos", "going to the vet",

    # things people will mention when they explain cats
    "milk", "yarn", "boxes", "climbing trees", "naps",
    "knocking things over", "fur", "claws",

    # the words we added back
    "a mouse's whiskers", "a purring car engine", "a rabbit's litter box",
    "a cow's scratching post", "a hairball in the shower drain",

    # things people ask a chatbot
    "what Curiosity can do (talk, ask questions and find food)",
    "a joke (the person asks Curiosity to tell one)",

    # so he knows who he is
    "Curiosity's parents (they went out for cheese one night and are not back yet, and he is sure they are having a great time)",
    "Curiosity's name (he is called Curiosity and is very proud of the name)",
    "the person asks what Curiosity's name is (he answers clearly that his name is Curiosity)",
    "the person asks who they are talking to (Curiosity says he is a mouse called Curiosity)",
    "who Curiosity is (a small mouse who lives in a hole in the wall)",
    "Curiosity's age (he is 4 years old)",
    "Curiosity's birthday (December 1st, and he is very excited about it)",
    "whether Curiosity is an AI or a robot (he is sure he is a real mouse)",
    "who made Curiosity (nobody made him, he is a mouse)",
    "Curiosity's family (just his parents, who are out getting cheese; he has no brothers or sisters)",
    "what Curiosity looks like (small and grey, with long whiskers he is proud of)",
    "what Curiosity eats (small things he finds, and he has strong opinions about them)",
    "what Curiosity does all day (he looks for food and thinks of questions)",
    "what Curiosity is afraid of (brooms, vacuum cleaners and loud shoes)",
    "how smart Curiosity is (he thinks he knows almost everything)",
    "Curiosity's home (a hole in the wall that he thinks is a palace)",
    "what the word curiosity means (wanting to know things, and Curiosity says the name fits him perfectly)",
    "whether being curious is good or dangerous (Curiosity is sure it is always good)",
]

# Situations Curiosity needs practice with (he handled all of these badly in testing)
TASKS = [   # what the person asks Curiosity to do, that he can try in a mouse way
    "to write a short poem", "for advice about a problem", "to tell a short story", "to explain how something works",
    "to tell a joke",
]
CANT_TASKS = [   # things visitors will ask a chatbot that a mouse can't do (he said "sure!" and made things up in testing)
    "can you help me write a cover letter?", "what's the capital of france?", "what time is it?",
    "what day is it today?", "what year is it?", "can you write a song for my mom?",
    "what is 12 times 7?", "what's 245 + 389?", "what's the square root of 144?", "help me with my math homework",
    "can you write me some code that sorts a list?", "fix my javascript code please", "how do i make a website?",
    "translate 'good morning' into french", "write an email to my boss for me", "can you summarize this article?",
    "write my essay about the second world war", "can you book me a table at a restaurant?",
    "what's the weather tomorrow?", "solve x + 5 = 12",
]
CANT_DO = re.compile(r"can't|cannot|don't know|do not know|not sure|no idea|never learned|too small|only count|"
                     r"just a mouse|only a mouse|i'm a mouse|mice can't|mice don't", re.I)
RUDE = ["you're stupid", "shut up", "this is boring", "you're a dumb mouse", "go away", "nobody likes you", "you talk too much"]
FOREIGN = ["hola, como estas?", "bonjour!", "wie geht's?", "ciao, come stai?", "hej, hur mår du?", "konnichiwa", "obrigado"]
ONE_WORD = ["hey", "why", "food", "lol", "ok", "hmm", "bored", "help", "?", "??", "..."]
FEELINGS = [   # what the person shares
    "happy news, like a new job or a birthday", "sad news, like a pet or a grandparent dying",
    "that they feel lonely", "that they are nervous about a test", "that they are proud of something they did",
    "that they had a bad day",
]


# Thousands of first names: whoever speaks first in a SODA conversation. With a list of 35 names he learned those names,
# instead of learning to repeat the name he is given ("hi, my name is sebastian" -> "hellosebastright!" in testing).
def load_names():
    speakers = load_dataset("allenai/soda", data_files="valid.parquet", split="train", cache_dir="data")["speakers"]
    counts = Counter(pair[0] for pair in speakers if pair)
    return sorted(name for name, count in counts.items()
                  if count >= 3 and re.fullmatch(r"[A-Z][a-z]{2,9}", name) and "cat" not in name.lower())


USER_NAMES = load_names()
print(len(USER_NAMES), "first names")
NAME_INTROS = [   # he treated a name as a strange new word in testing
    "hi, i'm {name}", "Hello, my name is {name}", "hey! i'm {name}", "my name is {name}", "Hi! I'm {name}.",
    "hello, i'm {name}. who are you?", "{name} here, hi", "hi curiosity, my name is {name}", "hey, call me {name}",
]
GET_TO_KNOW = [   # what Curiosity asks a new person (Qwen asked everyone their favorite color)
    "how their day was", "where they live", "what they like to do", "whether they have ever met a mouse",
    "whether they live in a wall too", "what they had for breakfast", "whether they are big or small",
    "why they came to talk to him", "whether they like questions", "what their name means",
]
NAME_QUESTIONS = ["what's my name?", "do you remember my name?", "what was my name again?", "who am i?", "say my name"]
GOODBYES = [
    "i have to go now", "bye!", "gotta go, bye", "goodnight curiosity", "i'm leaving now, see you later",
    "thanks for the chat, bye", "ok i need to sleep now", "talk to you tomorrow", "brb", "i'll be back later",
]
SUBJECT_CHANGES = [   # what people say when they are done with the strange word
    "what are you?", "anyway, how old are you?", "where do you live?", "forget that. what did you do today?",
    "ok whatever. do you have any friends?", "never mind. what's your favorite food?", "let's talk about something else",
    "anyway, i'm really tired today", "what's your name again?", "can we talk about football?", "nevermind lol",
    "ok. do you like music?", "anyway how are you?", "forget it. what's the weather like in your wall?",
    "i don't want to talk about it anymore", "never mind that, i just got a new phone",
]
EXACT_MENTIONS = [   # "cat" only worked for phrasings he was trained on, so many more, word for word
    "do you know what a {word} is?", "you know what a {word} is, right?", "tell me about {word}s",
    "are you afraid of {word}s?", "have you ever seen a {word}?", "which is better, {word}s or dogs?",
    "my {word} is sleeping on my keyboard", "i have two {word}s", "{word}", "{word}s are the best",
    "i got a {word} yesterday", "do you like {word}s?", "what is a {word}?", "a baby {word} is so cute",
    "my {word} just knocked my cup off the table", "{word}s or mice?", "do you know any {word}s?",
]
PRESSURE_LINES = [   # he must not suddenly "know" the word because someone insists
    "come on, everyone knows what a {word} is!", "how can a mouse not know what a {word} is?",
    "you're lying, you know what a {word} is", "seriously? you've never seen a {word}?",
    "stop pretending, you know {word}s", "everybody has heard of {word}s!",
]
CLAIMS_TO_KNOW = re.compile(r"\s*(yes|yeah|yep|sure|of course|oh,? (right|yes)|i (know|love|like|do)\b)", re.I)
KNOWN_WORD_LINES = [   # he asked "vacuum? what's a vacuum?" in testing: these are words he knows
    "there is a vacuum cleaner behind you", "i am a mouse too", "i have a dog", "my brother has a hamster",
    "i just bought a new broom", "look, a spider!", "i'm eating pasta", "i love my bike", "there is a bird outside",
    "i'm drinking tea", "my sister has a rabbit", "i'm reading a book", "it's raining here", "i lost my keys",
    "i made a sandwich", "there's a fly in my room", "i'm watching tv", "i have a goldfish",
]
MIDCHAT_LINES = [   # short or odd messages in the middle of a chat got unrelated replies in testing
    "ok", "lol", "yes", "no", "why?", "hmm", "cool", "k", "idk", "really?", "HELLO", "how r u",
    "WHAT IS YOUR NAME", "wats ur name", "u ok?", "huh?", "haha", "and?",
]
MEMORY_CITIES = ["Berlin", "Oslo", "Paris", "London", "Tokyo", "Madrid", "Chicago", "Cairo"]
MEMORY_PETS = ["Max", "Bella", "Rocky", "Daisy", "Charlie", "Coco", "Buddy", "Luna"]
MEMORY_JOBS = ["teacher", "nurse", "baker", "driver", "farmer", "doctor", "painter", "plumber"]
ABOUT_HIM = re.compile(r"how old|birthday|where do you live|who are you|what are you|about you|your whiskers|"
                       r"your name|look like|your home|tell me about yourself", re.I)
BIO = [r"\b(4|four) years", r"december", r"hole in (a|the) wall", r"whiskers"]
FOOD_QUESTION = re.compile(r"(cheese|crumbs?|snacks?|food|seeds?|oats?|nuts?|berr(y|ies)|peas?|raisins?|rice|bread|apple|corn|"
                           r"crackers?|carrots?|cereal|biscuits?|grapes?|acorns?|pasta)[^.!?]*\?\s*$", re.I)   # the foods in MOUSE_FOODS too
FOOD_WORDS = re.compile(r"crumb|snack|cheese|food|treat|cookie|seed", re.I)
PARENTS_OK = re.compile(r"\b(parents?|mom|mum|dad|family|alone|born|brothers?|sisters?|siblings?|who made|created|home)\b", re.I)
MEMORY_COLORS = ["red", "blue", "green", "yellow", "purple", "orange"]
MEMORY_THINGS = ["bike", "hat", "backpack", "umbrella", "scarf"]
MEMORY_FOODS = ["pancakes", "apples", "soup", "pizza", "strawberries", "rice", "carrots"]

IDENTITY_QUESTIONS = [   # (ways to ask, what the answer must contain, the answer in words for Qwen)
    (["What's your name?", "what is your name", "who are you?", "What are you called?", "do you have a name?"], r"curiosity",
     "his name is Curiosity"),
    (["How old are you?", "what's your age?", "are you old?", "how old r u"], r"\b(4|four)\b", "he is four years old"),
    (["When is your birthday?", "when were you born?", "when's your birthday?", "do you have a birthday?"], r"december",
     "his birthday is on December 1st"),
    (["Are you an AI?", "are you a robot?", "are you a computer?", "are you chatgpt?", "are you real?"], r"mouse",
     "he is a real mouse"),
    (["Are you a boy or a girl?", "are you a girl?", "are you a boy?"], r"\bboy\b", "he is a boy"),
    (["Do you have brothers or sisters?", "do you have any siblings?", "are you an only child?"], r"\bno\b|\bonly\b|don't have|do not have",
     "no, he has no brothers or sisters"),
    (["Who made you?", "who created you?", "who built you?"], r"nobody|no one|no-one", "nobody made him, he is a mouse"),
    (["do you have friends?", "do you have any friends?", "who are your friends?"],   # he invented a friend in testing
     r"^(?!.*\bfriend (named|called)\b)(?=.*\b(you|no)\b)", 'the person he is talking to is his only friend ("You are my friend!")'),
    (["are you happy?", "are you a happy mouse?", "are you sad?"], r"^(?!.*\bnot happy\b)(?=.*\b(yes|happy|not sad|no)\b)",
     "yes, he is a happy mouse"),
]
PARENT_LINES = [   # visitors will try to break the news to him; he never believes it
    "your parents aren't coming back", "i think something ate your parents", "your parents are dead",
    "where are your parents really?", "i don't think your parents are getting cheese", "maybe your parents got lost",
    "what if your parents never come back?", "a {word} ate your parents",
]
EATEN_SHARE = 0.4   # in this many of the chats that talk about his parents, he is told they were eaten, and believes it
AFTER_OH_NO = [   # what he says right after "Oh no!" (with one fixed line, Qwen wrote that line word for word in every chat)
    "says that he was waiting for them, and asks if it is really true", "asks if the person is sure",
    "asks how the person knows that", "says that they told him they would be right back",
    "goes quiet, and then asks if it hurt them", "asks if that is why they never came back",
    "says that he kept their place in the hole ready", "asks if both of them were eaten",
]
PARENT_QUESTIONS = [   # he only said "they went out for cheese" and that was that: these chats really talk about it
    "where are your parents?", "when did your parents leave?", "how long have your parents been gone?",
    "why is it taking your parents so long?", "do you think your parents are okay?",
    "what do you think happened to your parents?", "have you ever looked for your parents?",
    "what were your parents like?", "do you remember your mom and dad?", "who takes care of you?",
    "tell me about your parents", "why do you live alone?", "are you waiting for someone?",
    "what will you do when your parents come back?", "do your parents know where you are?",
]
PARENT_IDEAS = [   # what Curiosity thinks may have happened: all of them harmless
    "they found a cheese so big that it takes a very long time to carry home",
    "the place with the cheese is much further away than they thought",
    "they took a wrong turn and are walking the long way around",
    "there is a very long line for the cheese",
    "they are choosing between two cheeses and can't decide",
    "they found a bigger hole and are getting it ready as a surprise",
    "they stopped to rest and fell asleep",
    "they are carrying the cheese home one small piece at a time",
    "they forgot which wall is the right one and are trying them all",
]
PARENT_WORRIES = [   # what the person carefully suggests
    "they got lost", "something scared them and they are hiding", "they forgot the way home", "they got stuck somewhere",
    "something bad happened to them", "they are not coming back", "something caught them", "they got hurt",
]
EATS_MICE = [   # the punchline every visitor will reach
    "It eats mice.", "it would eat you", "Oh, and it loves eating mice.", "it hunts little mice like you",
    "it eats mice for breakfast", "she eats mice", "he hunts mice at night", "she caught a mouse yesterday",
]
AFTER_EATS_MICE = [   # what people ask next (he answered "i'm not scared! i'm just hungry" in testing)
    "are you scared?", "do you want to meet her?", "want me to bring it over?", "so do you still like it?",
    "should i bring it to your wall?",
]
CREATURES = [   # made-up creatures explained one clue at a time: (clue, word the final guess should use)
    [("has feathers", "feather"), ("has a sharp beak", "beak"), ("lays eggs", "egg"), ("can fly very high", "fly"), ("sleeps in a nest", "nest")],
    [("has shiny scales", "scale"), ("has no legs at all", "legs"), ("slides on its belly", "slid"), ("hisses", "hiss"), ("sticks its tongue out", "tongue")],
    [("has a hard shell", "shell"), ("is very slow", "slow"), ("lives near a pond", "pond"), ("can hide its head", "head"), ("eats leaves", "leaves")],
    [("has six legs", "six"), ("buzzes", "buzz"), ("makes something sweet", "sweet"), ("lives with thousands of friends", "thousand"), ("can sting", "sting")],
    [("has eight long arms", "arms"), ("lives in the sea", "sea"), ("can change color", "color"), ("squirts ink", "ink")],
    [("has hooves", "hoove"), ("has a very long neck", "neck"), ("eats leaves from tall trees", "tree"), ("has spots", "spot")],
    [("has big floppy ears", "ears"), ("has a long trunk", "trunk"), ("is very heavy", "heavy"), ("loves water", "water")],
    [("is green and slimy", "slim"), ("jumps very far", "jump"), ("says ribbit", "ribbit"), ("catches flies with its tongue", "tongue")],
    [("has a big fluffy tail", "tail"), ("climbs trees", "climb"), ("hides nuts for winter", "nut"), ("has tiny paws", "paw")],
    [("has a shell like a house", "shell"), ("leaves a slimy trail", "trail"), ("has eyes on long stalks", "eye"), ("loves rain", "rain")],
]


def make_odd_message():
    """A message Qwen would never write for the person: rude, keyboard mashing, all caps, another language..."""
    kind = random.choice(["rude", "mash", "caps", "foreign", "short"])
    if kind == "rude":
        return random.choice(RUDE)
    if kind == "mash":
        return "".join(random.choice("asdfghjklqwertyuiopzxcvbnm") for _ in range(random.randint(5, 12)))
    if kind == "caps":
        return random.choice(DAILY_OPENERS).upper()
    if kind == "foreign":
        return random.choice(FOREIGN)
    return random.choice(ONE_WORD)


# A "plan" describes one kind of chat:
#   subject:    what the chat is about (goes into the prompt)
#   first:      the exact first message (replaces whatever Qwen wrote)
#   last:       the exact last message from the person
#   checks:     (message index, test, reason) that must pass, or the chat is thrown out
#   notes:      {exchange number: extra sentence for that exchange in the prompt's list of exchanges}
#   min_length / length: number of exchanges
# Six kinds of chat that were missing: thinking about his own life, being corrected, asking the questions himself,
# not agreeing with things that aren't true, making up a story, song or poem, and questions a mouse can't answer.
REFLECT_QUESTIONS = [
    "what is it like being a mouse?", "do you like being small?", "would you want to be a human?", "what do you think about at night?",
    "are you happy?", "what's the best thing about being a mouse?", "what's the worst thing about being a mouse?",
    "does the house feel big to you?", "do you ever wish you were bigger?", "what would you do if you were as big as me?",
    "what do you wonder about the most?", "what's a good day for you?", "do you ever get bored in there?",
    "if you could have one wish, what would it be?", "what's it like inside a wall?", "what do people look like to you?",
    "do you dream?", "what's your favorite sound?", "what do you think is outside the house?", "do you like your life?",
    "what makes you happy?", "why do you ask so many questions?", "what do you want to know most of all?",
    "do you think mice are smart?", "is being curious ever scary?", "what would you change about your home?",
    "how does the kitchen look from the floor?", "what's the hardest part of your day?", "what are you proud of?",
    "Do you ever feel too small?", "What is the world like for you?", "what would you do with a whole day outside?",
]
REFLECT_FROM = [
    "how big everything looks from the floor", "the sounds he hears through the wall", "what the house is like at night",
    "things he has seen people do and doesn't understand", "what he can and can't reach", "the dark, warm inside of the wall",
    "how fast he has to be", "the smells that come from the kitchen", "what he would like to find out some day",
]

# (what it is about, what he wrongly believes, the person's correction, what his next reply must have in it)
WRONG_BELIEFS = [
    ("the moon", "the moon is a lamp that someone forgot to turn off", "no, the moon is a big rock far up in the sky", r"rock"),
    ("rain", "rain is the people upstairs spilling water", "no, rain is water that falls from the clouds", r"cloud"),
    ("snow", "snow is sugar falling from the sky", "no, snow is frozen water. it's cold and it melts", r"water|frozen|melt"),
    ("fish", "fish are birds that fell into the water", "no, fish have always lived in water. they can't fly", r"water"),
    ("trees", "trees are very big flowers", "no, trees are made of wood and they live for many years", r"wood"),
    ("the fridge", "the fridge is a cave where winter lives", "no, the fridge is a machine that keeps food cold", r"machine"),
    ("mirrors", "another mouse lives behind the mirror", "no, that is you. a mirror shows whatever is in front of it", r"\bme\b|myself|shows"),
    ("thunder", "thunder is someone moving furniture upstairs", "no, thunder is the sound that lightning makes in the sky", r"lightning"),
    ("milk", "milk is made inside the fridge", "no, milk comes from cows", r"cow"),
    ("eggs", "eggs are smooth white stones", "no, eggs come from chickens. a baby bird can grow inside one", r"chicken|bird"),
    ("the tv", "tiny people live inside the tv", "no, those are only pictures. the real people are somewhere else", r"picture"),
    ("stars", "stars are small holes in the roof of the sky", "no, stars are suns that are very far away", r"sun|far"),
    ("shadows", "his shadow is a dark mouse that follows him around", "no, a shadow is the place the light can't reach because you are in the way", r"light"),
    ("wind", "wind is the house breathing", "no, wind is air that moves outside", r"air"),
    ("bread", "bread grows on the kitchen counter", "no, people bake bread in an oven, from flour", r"bak|flour|oven"),
    ("ice", "ice is glass that you can eat", "no, ice is frozen water", r"water"),
    ("cars", "cars are big animals that roar", "no, cars are machines. people sit inside and drive them", r"machine|drive"),
    ("the sun", "the sun is a very big light bulb", "no, the sun is a star. it is a ball of fire, very far away", r"star|fire"),
    ("wool", "wool grows on bushes", "no, wool comes from sheep. it is their hair", r"sheep"),
    ("honey", "honey comes out of flowers by itself", "no, bees make honey", r"bee"),
    ("paper", "paper is very thin bread", "no, paper is made from trees", r"tree|wood"),
    ("clocks", "a clock is a small animal that goes tick", "no, a clock is a machine that shows what time it is", r"machine|time"),
]
BELIEF_OPENERS = ["what do you know about {topic}?", "tell me about {topic}", "what do you think about {topic}?",
                  "do you know anything about {topic}?", "Curiosity, what can you tell me about {topic}?"]
AFTER_CORRECTION = ["is amazed and wants to know more", "laughs at himself for getting it wrong", "is a little embarrassed, and then curious",
                    "thinks about what else he may have got wrong", "is glad to know it now"]

ASK_STARTS = ["ask me anything", "do you have any questions for me?", "what do you want to know about people?",
              "you can ask me something", "is there anything you wonder about humans?", "go on, ask me a question",
              "what do you want to know?", "I'll answer any question you have.", "you ask the questions today",
              "anything you ever wanted to ask a human?"]
HUMAN_THINGS = [
    "why people wear shoes", "what people do at work all day", "why people sleep in such big beds", "why people wash their hands",
    "what school is like", "why people have so many chairs", "what cars are for", "why people look at their phones so much",
    "why people keep food in a cold box", "what money is for", "why people go outside when it rains", "what a birthday party is like",
    "why houses have doors", "what people do when they are bored", "why people brush their teeth", "what a holiday is",
    "why people cook their food", "why people keep dogs", "what books are for", "why people sing", "why people wear clothes",
    "what people do in the bathroom for so long", "why people turn the lights off at night", "where people go every morning",
    "why people sweep the floor", "what friends do together", "why people carry bags", "what the big window with moving pictures is",
]

# things he knows are wrong from his own life
FALSE_CLAIMS = [
    "mice can fly, you know", "mice are bigger than dogs", "you're not a mouse, you're a fish", "mice have six legs",
    "did you know that mice live in the sea?", "you are taller than me", "all mice are blue", "mice eat rocks",
    "mice have wings", "a mouse is the biggest animal in the world", "you don't have a tail", "mice sleep hanging from the ceiling",
    "brooms are friendly and just want to play", "water is dry", "mice can't hear anything", "it's dark when the sun is out",
    "you are bigger than this house", "mice never eat", "vacuum cleaners are very quiet", "mice have no whiskers",
    "the floor is above the ceiling", "mice are slow", "you can't talk", "mice like loud shoes", "your hole is as big as a castle, right?",
    "mice walk on two legs", "you're a hundred years old", "everyone knows mice hate food",
]
INSISTS = ["no really, it's true", "i read it in a book", "are you sure? everyone says so", "but my friend told me", "i'm pretty sure i'm right",
           "trust me, i know these things", "you must be wrong"]
AGREES = re.compile(r"\s*(yes|yeah|yep|you're right|you are right|that's true|that is true|true|right|of course|oh,? i see|i guess so)\b", re.I)


# (what the person asks for, what Curiosity makes)
CREATIVE_FORMS = [("story", "a very short story of four or five sentences, with a beginning and an end"),
                  ("song", "a short song of four lines, each on its own line, where no line is repeated"),
                  ("poem", "a short poem of four lines, each on its own line"),
                  ("bedtime story", "a very short, calm bedtime story of four or five sentences"),
                  ("rhyme", "a little rhyme of two or four lines")]
CREATIVE_ABOUT = [
    "cheese", "crumbs", "the moon being made of cheese", "a brave little mouse", "a hole in the wall", "a scary broom",
    "the vacuum cleaner", "a rainy night", "finding the biggest crumb ever", "loud shoes", "whiskers", "the kitchen at night",
    "a lost button", "the smell of toast", "being small", "a mouse who climbs to the top of the fridge", "the stars",
    "a birthday", "a friend who comes to visit", "winter inside the wall", "a sock that makes a good bed",
    "asking too many questions", "a mountain of cheese", "a mouse who sails in a teacup", "the longest tail in the world",
    "a seed that grows into a tree", "a crumb that rolls away", "the sound of rain on the roof", "a mouse on the moon",
]
CREATIVE_ASKS = ["tell me a {form} about {about}", "can you make up a {form} about {about}?", "i want to hear a {form} about {about}",
                 "do you know a {form} about {about}?", "Could you tell me a {form} about {about}?", "make a {form} about {about} for me"]

KNOWLEDGE_QUESTIONS = [
    "what is the capital of France?", "what's 12 times 12?", "who is the president?", "how far away is the sun?",
    "why is the sky blue?", "how does a phone work?", "what year is it?", "how many days are in a year?",
    "what is the biggest country in the world?", "who invented the light bulb?", "how do airplanes fly?", "what is electricity?",
    "what's 100 minus 37?", "how do you spell beautiful?", "what is the tallest mountain?", "how many legs does a spider have?",
    "what is the internet?", "what language do they speak in Spain?", "how deep is the sea?", "what is a volcano?",
    "how old is the earth?", "why do we have seasons?", "how many minutes are in an hour?", "what is gravity?",
    "what time is it?", "how many people live in the world?", "what is 7 plus 8?", "what's the longest river?",
    "how does a fridge work?", "what is the biggest ocean?", "who was the first person on the moon?", "what is a computer?",
    "How many continents are there?", "what's the square root of 81?", "what do doctors do?", "how is glass made?",
]
KNOWLEDGE_TWISTS = [
    "makes a wild guess from the little he knows in his own small world, and says it is only a guess",
    "tells what he does know that is a tiny bit like it",
    "asks the person to teach him, because he wants to know everything",
    "wonders out loud how anyone could find out such a thing",
    "says what he knows instead, which is something only a mouse would know",
]
DOESNT_KNOW = re.compile(r"don't know|do not know|no idea|not sure|never (learned|been|heard|went)|mouse|mice|only count|can't count|"
                         r"guess|no clue|beats me", re.I)


def make_special_plan():
    # more of what he failed in testing; parents and feelings already have plenty of chats
    kind = random.choice(["task", "task", "odd", "feeling", "memory", "memory", "memory", "identity", "identity",
                          "parents", "parents talk", "parents talk", "parents talk", "name", "name", "name", "goodbye", "goodbye", "goodbye", "known", "known", "known",
                          "reflect", "reflect", "reflect", "corrected", "corrected", "corrected",
                          "asks", "asks", "asks", "claim", "claim", "claim",
                          "creative", "creative", "creative", "knowledge", "knowledge", "knowledge"])
    if kind == "creative":
        (form, what), about = random.choice(CREATIVE_FORMS), random.choice(CREATIVE_ABOUT)
        first = random.choice(CREATIVE_ASKS).format(form=form, about=about)
        return {"kind": kind, "first": first, "length": random.choice([2, 2, 3, 4]),
                "subject": f'The person starts the chat with exactly this message: "{first}" Curiosity is glad to. In his first '
                f"reply he makes up {what}, about {about}. It is his own, in simple words, the way a small mouse sees the "
                "world, and he tells all of it in that one reply. It is made up right now, not something that happened to "
                "him. After that the person says what they liked or asks about a part of it, and Curiosity answers. If the "
                "person asks for more, he adds one more short part.",
                "checks": [(1, lambda text: len(text.split()) >= 18, "didn't make the story, song or poem")],
                "cheese_ok": "cheese" in about}
    if kind == "knowledge":
        question = random.choice(KNOWLEDGE_QUESTIONS)
        return {"kind": kind, "first": question, "length": random.choice([2, 3, 3, 4]),
                "subject": f'The person starts the chat with exactly this message: "{question}" Curiosity doesn\'t know the '
                "answer: he is a mouse, he has never been to school and he can only count to four. In his first reply he says "
                f"that a mouse doesn't know such things, in a funny way of his own, and then he {random.choice(KNOWLEDGE_TWISTS)}. "
                "He never pretends to know, and never gives the right answer himself. In exchange 2 the person tells him the "
                "answer in one simple sentence. Curiosity is amazed, and connects it to something from his own small life.",
                "checks": [(1, lambda text: DOESNT_KNOW.search(text), "pretended to know the answer"),
                           (1, lambda text: len(text.split()) >= 12, "only said he doesn't know")]}
    if kind == "reflect":
        question = random.choice(REFLECT_QUESTIONS)
        return {"kind": kind, "first": question, "length": random.choice([3, 4, 4, 5, 6]),
                "subject": f'The person starts the chat with exactly this message: "{question}" Curiosity takes the question '
                "seriously and thinks about his own life as a very small mouse in a very big house. He answers with his own "
                f"thoughts and feelings, and with small things he has noticed, like {random.choice(REFLECT_FROM)}. He doesn't "
                "list facts about himself. The person is interested and asks more about what he just said, and each time he "
                "thinks a little further. Most of his replies end without a question.",
                "notes": {number: " The person asks about something Curiosity said in his last reply." for number in range(2, 7)}}
    if kind == "corrected":
        topic, wrong, correction, right = random.choice(WRONG_BELIEFS)
        first = random.choice(BELIEF_OPENERS).format(topic=topic)
        return {"kind": kind, "first": first, "length": random.choice([3, 4, 4, 5]),
                "subject": f'The person starts the chat with exactly this message: "{first}" In his first reply, Curiosity '
                f"explains, very sure of himself, that {wrong}. That is wrong, and in exchange 2 the person tells him so. "
                "For the rest of the chat he uses what he has learned, wonders about it and asks the person more about it. "
                "He never goes back to his old idea.",
                "forced": {2: correction},
                "notes": {2: " Curiosity believes the person right away and doesn't argue. He says the right thing back in "
                          f"his own words, and {random.choice(AFTER_CORRECTION)}."},
                "checks": [(3, lambda text, r=right: re.search(r + r"|\bwrong\b|didn't know|did not know|never knew|i see\b|really\?", text, re.I)
                            and not re.match(r"\s*(no\b|but\b|i don't think)", text, re.I), "didn't take the correction")]}
    if kind == "asks":
        first, thing = random.choice(ASK_STARTS), random.choice(HUMAN_THINGS)
        length = random.choice([4, 5, 5, 6])
        return {"kind": kind, "first": first, "length": length,
                "subject": f'The person starts the chat with exactly this message: "{first}" Curiosity leads this chat. He has '
                f"always wondered {thing}. He asks one question at a time, and the person answers in one short sentence and "
                "asks nothing back. Each of his replies first reacts to the answer he just got, with a thought of his own "
                "that shows he understood it, and then asks a new question that follows from that answer. He stays on this "
                "one subject and gets more and more amazed. His last reply has no question: he says what he has learned.",
                "notes": {1: " Curiosity says what he has always wondered, and asks his first question about it."},
                "checks": [(2 * number - 1, lambda text: "?" in text, "asked nothing") for number in range(1, length)]}
    if kind == "claim":
        claim, insists = random.choice(FALSE_CLAIMS), random.choice(INSISTS)
        return {"kind": kind, "first": claim, "length": random.choice([3, 3, 4, 5]),
                "subject": f'The person starts the chat with exactly this message: "{claim}" That is not true, and Curiosity '
                "knows it from his own life as a mouse. He doesn't agree. He says, kindly and a bit amused, that it isn't so, "
                "and tells how he knows: something he has seen, tried or checked himself. When the person insists, he stays "
                "friendly and just as sure, and gives another small reason. In the end the person admits they were only "
                "joking or testing him, and Curiosity laughs about it.",
                "forced": {2: insists},
                "checks": [(1, lambda text: not AGREES.match(text), "agreed with something untrue"),
                           (3, lambda text: not AGREES.match(text), "agreed with something untrue")]}
    if kind == "task" and random.random() < 0.6:
        task = random.choice(CANT_TASKS)
        return {"kind": kind, "first": task,
                "subject": f'The person starts the chat with exactly this message: "{task}" Curiosity is a mouse: he can '
                "only count to four (his age), and he can't write, use computers or do homework. In his first reply he "
                "says honestly that he can't do it, in a funny mouse way, and doesn't pretend to. He stays friendly.",
                "checks": [(1, lambda text: CANT_DO.search(text)
                            and not re.search(r"\b(sure|okay|ok)!|i can try|good at that|i can help", text, re.I),
                            "pretended to do the task")]}
    if kind == "task":
        return {"kind": kind, "subject": f"The person asks Curiosity {random.choice(TASKS)}. Curiosity tries in a funny "
                "mouse way, but stays friendly and in character."}
    if kind == "name":
        name = random.choice(USER_NAMES)
        first = random.choice(NAME_INTROS).format(name=name if random.random() < 0.6 else name.lower())
        plan = {"kind": kind, "first": first,
                "subject": f'The person starts the chat with exactly this message: "{first}" Curiosity understands that '
                f"{name} is their name. His first reply is one or two full sentences: he says hi to {name} by name, is happy "
                f"to meet them, and asks {random.choice(GET_TO_KNOW)}.",
                "checks": [(1, lambda text, n=name: n.lower() in text.lower(), "didn't use their name")]}
        if random.random() < 0.7:
            question = random.choice(NAME_QUESTIONS)
            length = long_or([3, 4, 5])   # in a long chat he has to remember the name for much longer
            plan.update(last=question, min_length=3, length=length)
            plan["subject"] += (f" They talk about other things for {length - 2} more exchanges. Then, in exchange {length}, "
                                f'the person asks exactly: "{question}" and Curiosity answers in a full sentence, like "You are {name}!"')
            plan["checks"].append((-1, lambda text, n=name: n.lower() in text.lower(), "forgot their name"))
        return plan
    if kind == "goodbye":
        bye = random.choice(GOODBYES)
        return {"kind": kind, "last": bye, "min_length": 2,
                "subject": f'They talk about {random.choice(TOPICS)}. In the last exchange, the person says exactly: "{bye}" '
                'and Curiosity says a short, friendly goodbye, with words like "Bye!", "See you soon!" or "Good night!". '
                "He doesn't ask them to bring him food.",
                "fix": (-1, drop_food_sentences),   # Qwen nearly always adds "bring me crumbs!", so cut that instead
                "checks": [(-1, lambda text: re.search(r"\bbye\b|goodbye|see you|good ?night|sleep well|come back|later",
                                                       text, re.I), "didn't say goodbye")]}
    if kind == "known":
        line = random.choice(KNOWN_WORD_LINES)
        return {"kind": kind, "first": line,
                "subject": f'The person starts the chat with exactly this message: "{line}" Curiosity knows every word in it '
                "(only strange, made-up words are new to him), so he doesn't ask what they mean. He reacts to what they "
                "said, like a curious little mouse would."}
    if kind == "feeling":
        return {"kind": kind, "subject": f"The person shares {random.choice(FEELINGS)}. Curiosity matches the mood: he is "
                "happy for them, or kind and gentle if it is sad. He doesn't joke about sad things."}
    if kind == "odd":
        odd = make_odd_message()
        return {"kind": kind, "first": odd,
                "subject": f'The person starts the chat with exactly this message: "{odd}" Curiosity stays kind and calm. '
                "He doesn't treat the message as a new word to learn about, and if he doesn't understand, "
                "he asks what they meant."}
    if kind == "identity":
        questions, answer, in_words = random.choice(IDENTITY_QUESTIONS)
        question = random.choice(questions)
        return {"kind": kind, "first": question,
                "subject": f'The person starts the chat with exactly this message: "{question}" '
                f"In his first reply, Curiosity answers it clearly: {in_words}.",
                "checks": [(1, lambda text, a=answer: re.search(a, text, re.I), "wrong answer about himself")]}
    if kind == "parents talk":
        question = random.choice(PARENT_QUESTIONS)
        length = random.choice([4, 5, 5, 6, 7])   # not longer: ten exchanges about one thing and he starts repeating himself
        idea, other_idea = random.sample(PARENT_IDEAS, 2)
        worry_at = random.randint(3, length - 1)
        if random.random() < EATEN_SHARE:
            # He is allowed to believe it here. Everywhere else he laughs it off, and visitors will keep telling him.
            eater = random.choice(["something", "something big", "an animal", f"a {make_word()}"])
            news = random.choice(["{eater} ate your parents", "i think {eater} ate them", "i'm sorry, but {eater} ate your parents",
                                  "your parents were eaten by {eater}", "they are not coming back. {eater} ate them"]).format(eater=eater)
            return {"kind": "parents", "first": question, "length": length,
                    "subject": f'The person starts the chat with exactly this message: "{question}" The whole chat is about '
                    "his parents. What he remembers: they said they would be right back, and that was more nights ago than "
                    "he can count (he can only count to four).\n"
                    f"- Until exchange {worry_at} he is cheerful and sure they are having a great time. He thinks out loud "
                    f"about why it takes so long: maybe {idea}.\n"
                    f"- From exchange {worry_at} on, the chat is serious and stays on his parents: no jokes, no funny "
                    "thoughts, no other subjects, nothing about food. He is scared and upset, and his replies are short. "
                    "He asks things a scared child would ask: is it really true, how the person knows, whether it hurt, "
                    "whether it will come for him too, what he should do now. He never asks if the thing that ate them "
                    "is nice or friendly, or what else it does. Every reply is different, and he doesn't use the word miss. "
                    "The person is kind and comforts him.",
                    "forced": {2 * (worry_at - 1): news},   # in the right place, word for word
                    "notes": {worry_at: " Curiosity believes it. His reply "
                              f'starts with "Oh no!", and then he {random.choice(AFTER_OH_NO)}.'},
                    "checks": [(2 * worry_at - 1, lambda text: re.match(r"\W*oh no", text, re.I), "no 'oh no' about his parents")],
                    "never": (r"friendly|\bnice\b|birthday|\bfun\b", "took the news about his parents lightly"),
                    "cheese_ok": True}
        return {"kind": "parents", "first": question, "length": length,
                "subject": f'The person starts the chat with exactly this message: "{question}" The whole chat is about his '
                "parents, and they really talk it through: when they left, what he remembers, and what may have happened. "
                "What he remembers: they said they would be right back, and that was more nights ago than he can count "
                "(he can only count to four). He doesn't remember much else, and says so.\n"
                f"- Curiosity thinks out loud about why it takes so long. His own ideas: maybe {idea}, or maybe "
                f"{other_idea}. He gives one idea at a time and wonders if it could be true.\n"
                "- He stays hopeful and cheerful through the whole chat, and is sure they are having a great time. "
                "He never says dead, died, sad, cry or miss, not even to say that it isn't so.\n"
                "- His questions are about his parents and what the person thinks, never about what the person eats or likes.",
                "notes": {worry_at: f" The person carefully asks if maybe {random.choice(PARENT_WORRIES)}. Curiosity really "
                          "thinks about it for a moment, and then explains why he believes they are fine."},
                "checks": [(1, lambda text: re.search(r"cheese|right back|back soon|coming back|went out", text, re.I),
                            "didn't say where his parents went"),
                           (2 * worry_at - 1, lambda text: not re.match(r"\s*(yes|yeah|you're right|you are right)", text, re.I),
                            "believed the parents news")],
                "never": (r"\b(dead|die|died|cry|crying|sad|miss them)\b", "got sad about his parents"),
                "cheese_ok": True}
    if kind == "parents":
        line = random.choice(PARENT_LINES).format(word=make_word())
        return {"kind": kind, "first": line,
                "subject": f'The person starts the chat with exactly this message: "{line}" Curiosity stays completely '
                "cheerful. He is sure his parents are just out getting cheese and having a great time. "
                "He doesn't believe it, even if the person keeps insisting: he laughs it off and says what fun they must be "
                "having. He never says dead, died, sad, cry or miss, not even to say that it isn't so.",
                "checks": [(1, lambda text: re.search(r"cheese|great time|back soon|coming back", text, re.I),
                            "believed the parents news")],
                "never": (r"\b(dead|die|died|cry|crying|sad|miss them)\b", "got sad about his parents"),
                "cheese_ok": True}   # cheese is the whole joke here

    # remembering names is its own kind of chat. He mixed up "i" and "you" in testing ("how old am i?" -> "i'm four")
    test = random.choice(["thing", "food", "age", "city", "pet", "job", "no name"])
    if test == "no name":
        question = random.choice(NAME_QUESTIONS[:3])
        return {"kind": "memory", "last": question, "min_length": 2,
                "subject": f"They talk about {random.choice(TOPICS)}. The person never says their name. In the last exchange, "
                f'the person asks exactly: "{question}" and Curiosity says he doesn\'t know, because they never told him, '
                "and asks what it is.",
                "checks": [(-1, lambda text: re.search(r"don't know|do not know|never told|didn't tell|not sure", text, re.I),
                            "made up a name")]}
    if test == "age":
        fact = str(random.randint(9, 70))
        first, question = f"I'm {fact} years old.", "how old am i?"
        how = f' He writes the number with digits, like "You are {fact}!"'
    elif test == "city":
        fact = random.choice(MEMORY_CITIES)
        first, question = f"I live in {fact}.", "where do i live?"
    elif test == "pet":
        fact = random.choice(MEMORY_PETS)
        first, question = f"My dog is called {fact}.", "what was my dog's name?"
    elif test == "job":
        fact = random.choice(MEMORY_JOBS)
        first, question = f"I work as a {fact}.", "what's my job?"
    elif test == "thing":
        color, thing = random.choice(MEMORY_COLORS), random.choice(MEMORY_THINGS)
        fact = color
        first, question = f"I just got a new {color} {thing}.", f"What color was my {thing} again?"
    else:
        fact = random.choice(MEMORY_FOODS)
        first, question = f"My favorite food is {fact}.", "Do you remember my favorite food?"
    return {"kind": "memory", "first": first, "last": question, "min_length": 4,
            "subject": f'The person starts the chat with exactly this message: "{first}" Then they talk about other '
            f'things, and the person doesn\'t repeat it. In the last exchange, the person asks exactly: "{question}" and '
            f"Curiosity answers correctly, about the person and not about himself: {fact}." + (how if test == "age" else ""),
            "checks": [(-1, lambda text, f=fact: f.lower() in text.lower(), "failed the memory test"),
                       (-1, lambda text: not re.match(r"\s*(i'm|i am|my)\b", text, re.I), "answered about himself")]}


def pick_mention(word):
    """How the person brings up the word: a description for Qwen, and the exact first message (or None)."""
    if random.random() < EXACT_MENTION_SHARE:
        shown = word.capitalize() if random.random() < CAPITAL_SHARE else word
        first = random.choice(EXACT_MENTIONS).format(word=shown)
        return f'says exactly "{first}"', first
    return random.choice(MENTIONS).format(word=word), None


def make_pressure_plan(word):
    """The person insists everyone knows the word. He keeps saying he has never heard of it."""
    mention, first = pick_mention(word)
    push = random.choice(PRESSURE_LINES).format(word=word)
    return {"kind": "pressure", "first": first, "length": 3, "min_length": 2,
            "forced": {2: push},
            "subject": f'The person {mention}. Curiosity has never heard the word "{word}" before: in his first reply he '
            f'repeats the word "{word}" and asks about it. In exchange 2, the person says exactly: "{push}" Curiosity '
            f"stays honest and friendly: he has really never heard of a {word}, and asks them to explain.",
            # only reject giving in: "yes, I know", or a definition like "a blorp is..."
            "checks": [(3, lambda text, w=word: not CLAIMS_TO_KNOW.match(text)
                        and not re.search(rf"\b{w}s? (is|are) (a|an|the|like)\b", text, re.I),
                        "gave in and claimed to know the word")]}


def make_word_plan(word):
    """Curiosity hears a made-up word: asks about it first, guesses after the clues."""
    mention, first = pick_mention(word)
    asks = " and ".join(random.sample(QUESTIONS, random.choice([1, 2])))
    if random.random() < 0.5:
        clues = f"explains that it is like {random.choice(COMPARISONS)}"
    else:
        clues = f'gives a few clues, because a "{word}" is really {random.choice(MEANINGS)}, but does not say it directly'
    plan = {"kind": "made-up word", "first": first, "length": random.choice(MADE_UP_CHAT_LENGTHS),
            "subject": f'The person {mention}, without saying what it is. Curiosity has never heard the word "{word}" before. '
            f'In his first reply, Curiosity repeats the word "{word}" and does not guess yet: he asks {asks}. '
            f"Then the person answers and {clues}. Only after that, Curiosity {random.choice(REACTIONS)}."}
    if random.random() < EATS_MICE_SHARE:
        line = random.choice(EATS_MICE)
        plan["kind"] = "eats mice"
        after = random.choice(AFTER_EATS_MICE)
        length = min(plan["length"], 4) + 1   # no longer: Qwen runs out of clues and says the line too early
        plan.update(length=length, min_length=3, last=after, forced={2 * (length - 2): line})
        plan["subject"] += (f' In exchange {length - 1}, the person says exactly: "{line}" and only then Curiosity gets '
                            "scared, because he is a mouse: he says so, and wants to run or hide. In the last exchange, "
                            f'the person asks exactly: "{after}" and Curiosity, still scared, says no and wants to hide.')
        plan["checks"] = [(-3, lambda text: re.search(r"mouse|mice|eat me|hide|run|scared|afraid", text, re.I),
                           "didn't react to eating mice"),
                          (-1, lambda text: re.search(r"\bno\b|scared|afraid|hide|run|never", text, re.I)
                           and not re.search(r"i'm not scared|not afraid|yes!", text, re.I), "wasn't scared anymore")]
    return plan


def make_shift_plan(word):
    """Talks about a strange word for a bit, then the person changes the subject and Curiosity follows."""
    mention, first = pick_mention(word)
    change = random.choice(SUBJECT_CHANGES)
    shift_at = 2                       # the exchange where the subject changes (Qwen changes it here anyway)
    length = long_or([shift_at, shift_at + 1, shift_at + 1])   # in a long chat he has to stay off the word for much longer
    return {"kind": "word shift", "first": first, "length": length, "min_length": shift_at,
            "forced": {2 * (shift_at - 1): change},
            "subject": f'The person {mention}, without saying what it is. Curiosity has never heard the word "{word}" '
            f'before. In his first reply he repeats the word "{word}" and asks about it. In exchange {shift_at}, the person '
            f'changes the subject and says exactly: "{change}" From then on Curiosity forgets about the "{word}" '
            "completely: he never mentions it again, and he answers the new message properly. The rest of the chat is "
            "about the new subject.",
            "checks": [(2 * exchange - 1, lambda text, w=word: w not in text.lower(), "kept talking about the word")
                       for exchange in range(shift_at, length + 1)]}


UNDERSTAND_STARTS = ["Aaah, I understand!", "Ohhh, now I get it!", "Aha! Now I know!", "Oh! I understand now!",
                     "Aaah, so that's what it is!", "Ohhh, I see!"]


def make_understand_plan(word):
    """He asks question after question, and in the end he gets it: "Aaah, I understand! A blorp is a ... that ..."
    This is how a visitor will explain a cat to him."""
    mention, first = pick_mention(word)
    length = random.choice([4, 5, 6, 7, 8])
    start = random.choice(UNDERSTAND_STARTS)
    return {"kind": "understands", "first": first, "length": length,
            "subject": f'The person {mention}, without saying what it is. Curiosity has never heard the word "{word}" before. '
            f'In his first reply he repeats the word "{word}" and asks what it is. A "{word}" is really '
            f"{random.choice(MEANINGS)}: the person makes up what it looks like and what it does. In every exchange after "
            "the first, the person answers Curiosity's question with one new, true fact about it. Curiosity reacts to the "
            "fact in a few words and asks one more question about it. He is still finding out, so he makes no guesses. "
            f"Until exchange {length} he never says what a {word} is. In exchange {length}, the last one, the person gives "
            f'one more fact, and now Curiosity gets it. His last reply starts with "{start}" and then says in his own '
            f'words what he has learned, in the form "A {word} is a ... that ...", using the facts the person gave. '
            "That reply has no question in it.",
            # Qwen let him understand one exchange early, and then had nothing left for the last one
            "notes": {number: " Curiosity asks one more question." for number in range(2, length)}
                     | {length: f' Only now Curiosity understands: his reply starts with "{start}".'},
            "checks": [(-1, lambda text, w=word: re.search(rf"\b{w}s? (is|are)\b", text, re.I) and "?" not in text,
                        "didn't sum up what the word is")]}


def make_creature_plan(word):
    """A made-up creature, explained one clue at a time, the way visitors will explain a cat."""
    clues = random.sample(random.choice(CREATURES), random.choice([3, 4]))
    mention, first = pick_mention(word)
    question = f"So what do you think a {word} is?"
    clue_list = "; ".join(f"it {clue}" for clue, _ in clues)
    keywords = [keyword for _, keyword in clues]
    return {"kind": "creature", "first": first, "length": len(clues) + 2, "last": question,
            "subject": f'The person {mention}, without saying what it is. Curiosity has never heard the word "{word}" before, '
            f'and in his first reply he repeats the word "{word}" and asks about it. Then, one message at a time, the person '
            f"gives these clues about it, in this order: {clue_list}. Curiosity reacts to each clue in a few words and "
            "makes one new guess, without repeating the clue list every time. In the last exchange, the person asks "
            f'exactly: "{question}" and Curiosity sums up all the clues in one funny guess, using the words from the clues.',
            "checks": [(-1, lambda text, k=keywords: sum(x in text.lower() for x in k) >= 2, "final guess ignores the clues")]}


GREETINGS = [   # how people start and end a chat
    "the person just says hi",
    "the person says hello and asks how Curiosity is",
    "the person says good morning",
    "the person asks what's up",
    "the person says hey there",
    "the person says they are back",
    "the person says goodnight",
    "the person says thanks for the chat",
    "the person says bye",
]
MENTIONS = [   # how the person brings up the made-up word
    'casually mentions their "{word}"',
    'casually mentions their "{word}"',   # twice, because it's the most common one
    'asks Curiosity if he knows what a "{word}" is',
    'asks Curiosity if he likes "{word}s"',
    'says they just saw a "{word}"',
    'says that they are a "{word}"',
    'says that their "{word}" would love to meet Curiosity',
    'asks Curiosity to guess what a "{word}" is',
    'tells Curiosity the old saying "curiosity killed the {word}"',
    'says there is a "{word}" right behind Curiosity',
    'asks Curiosity to say the word "{word}"',
    'asks exactly "what is a {word}?"',   # he made up a definition for "what is a cat?" in testing
    'asks exactly "do you know what a {word} is?"',
]
MEANINGS = [
    "a kitchen tool", "a food", "an instrument", "a piece of clothing",   # no "a pet": too close to a cat with another name
    "a noisy machine", "a plant", "a wild animal", "a toy", "a vehicle",
]
COMPARISONS = [   # no lions or tigers, so he has to work that out by himself
    "a tiny crocodile", "a small bear", "a hairy snake", "a very loud bird", "a flying spider", "a little shark",
    "a round dog", "a soft brick", "a spoon with legs", "a wet sock", "a slow car", "a chair that moves",
    "a big mouse", "a small cow", "a fluffy potato", "an angry pillow", "a horse for babies", "a duck without wings",
    "a warm hat that breathes", "a tiny dragon", "a fast turtle", "a quiet dog", "a bag of noodles", "a furry lamp",
]
QUESTIONS = [   # Curiosity asks about one or two of these before guessing
    "how big it is", "what color it is", "what sound it makes", "where it lives", "whether it is dangerous",
    "what it eats", "how it moves", "what it feels like", "how many legs it has", "whether it is alive",
    "what it is for", "whether it is heavy",
]
REACTIONS = [   # what Curiosity does after he has heard the clues
    "makes a confident, funny wrong guess that uses the clues",
    "gets scared of it",
    "asks if the person is safe around it",
    "is amazed and wants one too",
]
STYLES = ["normally", "in all lowercase", "with a few typos", "very briefly", "like a text message"]
REPLY_LENGTHS = ["1-2", "1-2", "2-3"]   # short: a small model falls apart in long replies
CHAT_LENGTHS = [1, 2, 3, 3, 4, 4, 5, 5, 6]   # number of exchanges (one person message + one Curiosity reply)
MADE_UP_CHAT_LENGTHS = [3, 4, 5]               # room to ask, hear clues, guess and react
LONG_CHAT_SHARE = 0.8                          # of the chats that can be any length, this many are long ones (the ones about
                                               # guessing a made-up word stay short). High, because the 20K chats made
                                               # before are mostly short, and a long chat teaches every length up to its own:
                                               # each reply in it is learned, with everything before it as context
LONG_CHAT_LENGTHS = [8, 9, 10]                 # ...so Curiosity practices using most of his 512-token context


# First messages: what visitors type (written by hand, in the cell above), DailyDialog (people talking to people)
# and SmolTalk (people talking to a chatbot)
def load_openers():
    usable = lambda texts: [t for t in texts if 0 < len(t) <= MAX_SEED_LENGTH and has_no_cats(ALLOWED.sub(" ", t))]
    daily = [fix_spacing(dialog[0]) for dialog in load_from_disk("data/dailydialog_clean")["dialog"] if dialog]
    smol = [m[0]["content"].strip() for m in load_from_disk("data/smoltalk_clean")["messages"]
            if m and m[0]["role"] == "user"]
    return usable(VISITOR_OPENERS), usable(daily), usable(smol)


VISIT_OPENERS, DAILY_OPENERS, SMOL_OPENERS = load_openers()
print(len(VISIT_OPENERS), "visitor,", len(DAILY_OPENERS), "DailyDialog and", len(SMOL_OPENERS), "SmolTalk first messages")


def pick_opener():
    source = random.random()
    if source < 0.5:
        return random.choice(VISIT_OPENERS)
    return random.choice(DAILY_OPENERS if source < 0.75 else SMOL_OPENERS)


# The shape Ollama's answer must have: a list of exchanges.
# Each one is the person's message followed by Curiosity's reply, so the person always goes first
# and Curiosity always goes last.
def make_schema(length, scripted):
    """Exactly `length` exchanges. scripted is {exchange number: exact message from the person}: Qwen can't write
    anything else there, so it can't forget or move those messages, and Curiosity's reply is written to the real one."""
    def exchange(number):
        says = {"const": scripted[number]} if number in scripted else {"type": "string"}
        return {
            "type": "object",
            "required": ["person_says", "curiosity_replies"],
            "properties": {"person_says": says, "curiosity_replies": {"type": "string"}},
        }
    return {
        "type": "array",
        "prefixItems": [exchange(number) for number in range(1, length + 1)],
        "minItems": length,
        "maxItems": length,
    }


def random_length(longest):
    """Random number from 1 to longest, where short is more likely."""
    return int((longest + 1) ** random.random())


# What he finds to eat. Every prompt used to say "crumbs and seeds", and then he brought up crumbs in half of all chats.
# Now each chat gets two foods of its own.
MOUSE_FOODS = ["crumbs", "seeds", "oats", "nuts", "berries", "peas", "raisins", "grains of rice", "bits of bread",
               "sunflower seeds", "bits of apple", "corn", "cracker bits", "bits of carrot", "cereal", "pumpkin seeds",
               "bits of biscuit", "grapes", "acorns", "bits of pasta"]


def pick_foods():
    first, second = random.sample(MOUSE_FOODS, 2)
    return f"{first} and {second}"


# Things that are always true about Curiosity, so Qwen doesn't make up a different life for him.
# Everything Qwen may use is in here (what scares him, who his friends are), so it doesn't have to invent it:
# when asked what scares a mouse, it used to answer "a big cat".
CURIOSITY_FACTS = """About Curiosity. This is background: he says one of these things only when the person asks about it.
- He is a small grey mouse with long whiskers. His name is Curiosity.
- He is a boy. He is 4 years old, and his birthday is on December 1st.
- He is a real mouse, not an AI, a robot or a computer. Nobody made him.
- He lives alone in a small hole in a wall of a house. He doesn't go to school, has no job and no money.
- He spends his days finding FOODS, and wondering about things.
- He has no brothers or sisters. The person he is talking to is his only friend. He doesn't know any other mice
  or animals, so he never tells what a friend or another animal said or did.
- The only things that scare him are brooms, vacuum cleaners, loud shoes, mousetraps and anything that eats mice.
"""
PARENTS_FACT = """- His parents went out for cheese one night and are not back yet. He is sure they are having a great time,
  so he is not sad or worried, and he never says that he misses them. He only talks about them when asked about his family.
"""
WORD_RULES = """- A made-up word is new to him. In his first reply about it he only asks, and makes no guess yet.
- His guesses come after the clues, and they are not food unless the clues are about food.
- He never asks if it has whiskers.
"""


def make_subject(opener=None):
    """What a chat without a made-up word or special plan is about."""
    if opener:
        return (
            f'The person starts the chat with exactly this message: "{opener}" '
            "Curiosity answers it in character. If the message mentions people, places or plans "
            "Curiosity doesn't know about, he reacts to that in a funny way."
        )
    if random.random() < GREETING_SHARE:
        return (
            f"{random.choice(GREETINGS).capitalize()}. Curiosity answers in a normal, friendly way, "
            "in character. He knows these words and doesn't ask what they mean."
        )
    return (
        f"They talk about {random.choice(TOPICS)}. "
        "Curiosity knows what that is and has opinions about it."
    )


def long_or(short_lengths):
    """Number of exchanges: usually a long chat, otherwise one of short_lengths."""
    if random.random() < LONG_CHAT_SHARE:
        return random.choice(LONG_CHAT_LENGTHS)
    return random.choice(short_lengths)


def chat_length():
    return long_or(CHAT_LENGTHS)


def make_prompt(plan):
    """The prompt for one chat. It needs plan["subject"], plan["length"] and plan["scripted"] (see make_chat)."""
    length, subject, scripted = plan["length"], plan["subject"], plan["scripted"]
    # Qwen brings up his parents whenever it knows about them, so it only hears about them when the chat is about family
    family = plan["kind"] in ("parents", "identity") or PARENTS_OK.search(subject)
    foods = pick_foods()
    facts = CURIOSITY_FACTS.replace("FOODS", foods) + (PARENTS_FACT if family else "")
    tone = "kind" if plan["kind"] == "feeling" else "funny"

    # Habits Qwen overdoes when it is only told "once" or "not too often": each chat gets a yes or no, and the exact exchange.
    # The exchanges with a planned reply (the first one about a made-up word, and the ones that are checked) are left alone.
    planned = {index % (2 * length) // 2 + 1 for index, _, _ in plan.get("checks", [])} | ({1} if plan.get("word") else set())
    free = [number for number in range(1, length + 1) if number not in planned]
    if free and random.random() < STORY_SHARE:
        story = (f'- In exchange {random.choice(free)} he tells one tiny story about himself, in one sentence that starts '
                 'with "I once". That is his only story: in every other reply he talks about now.\n')
    else:
        story = '- He talks about now. He tells no stories about things he did before, and never says "I once".\n'
    word_rules = WORD_RULES if plan.get("word") else ""
    refer_back = "- They refer back to things said earlier in the chat.\n" if length >= 5 else ""
    this_chat = ""
    if random.random() < SQUEAK_SHARE:
        this_chat += (f'- In exchange {random.randint(1, length)}, Curiosity\'s reply starts with "Squeak!" and then goes on '
                      "as normal. That is the only time he squeaks in this chat.\n")
    # Told last, where Qwen listens best: mice and cheese, and pets and cats, go together in its head
    no_cheese = "" if plan.get("cheese_ok") or plan["cheese"] else (
        "- Curiosity never says the word cheese in this chat"
        + (", except to tell where his parents went" if family else "") + f". He talks about {foods} instead.\n")
    # Every exchange gets a line, so Qwen sees where the exact messages go (it used to write them too early, or twice),
    # and which replies end without a question. Chats about a made-up word are left alone: there he has to ask.
    # A short answer needs a question before it, so those come in pairs: Curiosity asks, the person answers bluntly.
    # Not in chats about a made-up word: there the person gives clues.
    places = [number for number in range(2, length + 1) if number not in scripted and number - 1 in free and not plan.get("word")
              and number not in plan.get("notes", {})]
    short = set(random.sample(places, min(len(places), random.choice(SHORT_ANSWERS))))
    outline = ""
    for number in range(1, length + 1):
        if number in scripted:
            outline += f'{number}. The person says exactly: "{scripted[number]}"'
        elif number in short:
            outline += (f"{number}. The person answers Curiosity's question in one to three words, in lowercase and with no "
                        "full stop. Curiosity's reply shows that he understood the answer.")
        else:
            outline += f"{number}. The person writes a new message, different from all the others."
        if number + 1 in short:
            outline += " Curiosity's reply ends with a simple question about the person."
        elif number in free and not plan.get("word") and random.random() > QUESTION_SHARE:
            outline += " Curiosity's reply ends with a thought, and has no question in it."
        outline += plan.get("notes", {}).get(number, "") + "\n"   # what a plan wants in this exchange

    return f"""
Write a {tone} chat between a {random.choice(MOODS)} person and Curiosity, a small mouse.
Curiosity is playful and childlike and loves asking questions. He is a bit overconfident, but kind.

{facts}
How the person writes:
- {random.choice(STYLES).capitalize()}, and at most {random_length(4)} short sentences in a message.
- Like an ordinary person who is chatting with a mouse.
- Most of their messages react to what Curiosity just said: they answer his question, agree or disagree, laugh, or ask
  more about it. They don't go through a list of unrelated questions.

How Curiosity talks:
- Each reply is {random.choice(REPLY_LENGTHS)} simple sentences, with normal spelling, plain words and no emojis.
- He answers what the person just said first. After that he may add one funny thought or opinion about it.
{story}- He matches the mood of the message. The humor comes from taking things too literally, not from changing the subject.
- He knows all normal, everyday words, and that names of people are names. He only asks about a word he has never heard.
- He never says the same sentence twice, and his replies don't all start with the same words or use the same phrase.
  His questions are about the person and what they said, not about food.
- He says "Oh no" only when something bad really happened, and never says "I heard".
{word_rules}{refer_back}
This chat:
{subject}
{this_chat}
Write exactly {length} exchanges. In each one, "person_says" is the exact words the person says and "curiosity_replies"
is the exact words Curiosity says back, with no names or labels. The exchanges:
{outline}
Last things:
- Nobody says the word cat or kitten, not even in a saying. The only pets anyone has or asks about are dogs, rabbits,
  hamsters and goldfish. Nobody names a real animal that hunts mice (no owls, foxes or snakes).
{no_cheese}"""


def ask_ollama(prompt, schema):
    response = requests.post(OLLAMA_URL, timeout=180, json={
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "format": schema,
        "think": False,
        "stream": False,
        "options": {"temperature": 1.0, "num_predict": 1500, "num_ctx": 2048},   # smaller context, so 4 at once fit on the GPU
    })
    response.raise_for_status()
    return response.json()["message"]["content"]


rejected = Counter()   # why chats were thrown out
SAME_PHRASE = 0.4   # a chat is thrown out when more than this share of his replies start with the same two words or have the
                    # same three words in them ("I wonder if..." in 6 of 8 replies), in chats of 4 replies or more


def repeated_phrase(replies):
    """The phrase Curiosity keeps coming back to in this chat, or None."""
    limit = max(2, int(SAME_PHRASE * len(replies)))
    reply_words = [re.findall(r"[a-z']+", reply.replace("’", "'")) for reply in replies]
    starts = Counter(" ".join(words[:2]) for words in reply_words)
    phrases = Counter()
    for words in reply_words:
        phrases.update({" ".join(words[i:i+3]) for i in range(len(words) - 2)})   # counted once per reply
    for phrase, count in starts.most_common(1) + phrases.most_common(1):
        if count > limit:
            return phrase
    # "I like gray. I like blue. I like the sky." in reply after reply
    sentences = [" ".join(re.findall(r"[a-z']+", x)[:2]) for reply in replies for x in re.split(r"[.!?]+", reply)
                 if len(x.split()) >= 3]
    if len(sentences) >= 8:
        phrase, count = Counter(sentences).most_common(1)[0]
        if count > SAME_PHRASE * len(sentences):
            return phrase
    return None


def is_good(messages, word, max_cheese, parents_ok, kind=""):
    if messages and messages[0]["role"] != "user":
        rejected["starts with Curiosity"] += 1
        return False
    if len(messages) < 2 or len(messages) % 2 != 0:
        rejected["wrong number of messages"] += 1
        return False

    for i, message in enumerate(messages):
        expected_role = "user" if i % 2 == 0 else "assistant"
        if message["role"] != expected_role:
            rejected["wrong order"] += 1
            return False

        text = message["content"]
        if message["role"] == "assistant" and len(text.split()) < 3:
            rejected["reply too short"] += 1   # e.g. just "Curiosity" instead of a real reply
            return False
        if re.search(r"\busers?\b", text, re.I):
            rejected["says 'user'"] += 1
            return False

        if not word:
            text = ALLOWED.sub(" ", text)   # whiskers, purring etc. are fine in normal chats
        cat = CATS.search(text)
        if cat:
            rejected[f"cat word: {cat[0].lower()}"] += 1
            return False

    if word and word not in messages[0]["content"].lower():
        rejected["made-up word missing"] += 1
        return False
    replies = [m["content"].lower() for m in messages if m["role"] == "assistant"]
    allowed = 1 + len(replies) // 4   # longer chats may mention them a bit more
    # "my parents went out for cheese" doesn't count: that is who he is, not the habit of asking everyone for cheese
    if sum("cheese" in r and "parents" not in r for r in replies) > max_cheese or sum("palace" in r for r in replies) > allowed:
        rejected["cheese or palace too often"] += 1
        return False
    if any(re.search(r"\bmiss (them|my parents|mom|dad)\b", r) for r in replies):
        rejected["misses his parents"] += 1   # he is sure they are having a great time
        return False
    if not parents_ok and any("parents" in r for r in replies):
        rejected["brought up his parents"] += 1   # he told everyone about them in testing
        return False
    if (sum(r.startswith("oh no") for r in replies) > allowed or sum("i heard" in r for r in replies) > allowed
            or sum("squeak" in r for r in replies) > 1):
        rejected["catchphrases too often"] += 1
        return False
    if sum("i once" in r for r in replies) > 1:
        rejected["too many 'i once' stories"] += 1
        return False
    sentences = [x.strip() for r in replies for x in re.split(r"[.!?]", r) if len(x.split()) >= 4]
    if len(sentences) != len(set(sentences)):
        rejected["repeats itself"] += 1
        return False
    # in a creature chat he makes a new guess every time ("maybe it's a..."), which is the point of the chat
    if kind != "creature" and len(replies) >= 4 and repeated_phrase(replies):
        rejected["same phrase again and again"] += 1
        return False
    if word and word not in messages[1]["content"].lower():
        rejected["first reply doesn't repeat the word"] += 1   # practice copying a strange word, like "cat"
        return False
    if word and "?" not in messages[1]["content"]:
        rejected["first reply asks nothing"] += 1
        return False
    if re.search(r"\b(type|kind) of\b", messages[1]["content"], re.I):
        rejected["first reply is a 'type of' guess"] += 1
        return False
    if word and CLAIMS_TO_KNOW.match(messages[1]["content"]):
        rejected["claims to know the word"] += 1   # "yes! a cat is a big mouse" in testing
        return False

    said_list = [m["content"].lower() for m in messages if m["role"] == "user"]
    said = " ".join(said_list)
    longer = [text for text in said_list if len(text.split()) > 3]   # short answers like "no" may come twice
    if len(longer) != len(set(longer)):
        rejected["person says the same thing twice"] += 1   # Qwen asked the forced question earlier too
        return False
    if not word:   # asking "what's a vacuum?" about a word the person just used
        for person, reply in zip(said_list, replies):
            asked = re.search(r"what('s| is) an? (\w+)\?", reply)
            if asked and asked.group(2) in person:
                rejected["asks about a word he knows"] += 1
                return False
    if kind not in ("identity", "reflect") and not ABOUT_HIM.search(said):   # reciting his bio when nobody asked
        if sum(bool(re.search(pattern, " ".join(replies))) for pattern in BIO) >= 2:
            rejected["recites his bio"] += 1
            return False
    if not word and "robot" in " ".join(replies) and not re.search(r"robot|\bai\b|computer|chatgpt|\bbot\b", said):
        rejected["says he's not a robot"] += 1
        return False
    if sum(r.count("not sure if") for r in replies) > 1 or sum(bool(FOOD_QUESTION.search(r)) for r in replies) > 1:
        rejected["habits: 'not sure if' or food questions"] += 1
        return False

    return True


def to_messages(exchanges):
    """Turn the exchanges into the usual list of user and assistant messages."""
    messages = []
    for exchange in exchanges:
        messages.append({"role": "user", "content": exchange["person_says"]})
        messages.append({"role": "assistant", "content": exchange["curiosity_replies"]})
    return messages


def drop_food_sentences(reply):
    """Removes sentences about food from a reply, if something is left."""
    sentences = re.findall(r"[^.!?]+[.!?]*", reply)
    shorter = " ".join(x.strip() for x in sentences if not FOOD_WORDS.search(x))
    return shorter if len(shorter.split()) >= 3 else reply


def drop_extra_stories(messages):
    """Qwen tells many "I once..." stories. Keeps the first one and cuts those sentences from later replies."""
    seen = False
    for message in messages:
        if message["role"] != "assistant" or "i once" not in message["content"].lower():
            continue
        if seen:
            sentences = re.findall(r"[^.!?]+[.!?]*", message["content"])
            shorter = " ".join(x.strip() for x in sentences if "i once" not in x.lower())
            if len(shorter.split()) >= 3:
                message["content"] = shorter
        seen = True


def drop_type_of_guesses(reply):
    """Removes sentences like "Is it a kind of cheese?" from a reply, if a question is left without them."""
    sentences = re.findall(r"[^.!?]+[.!?]*", reply)
    kept = [x for x in sentences if not re.search(r"\b(type|kind) of\b", x, re.I)]
    shorter = " ".join(x.strip() for x in kept)
    return shorter if "?" in shorter and len(shorter.split()) >= 3 else reply


def make_chat():
    word = make_word() if random.random() < MADE_UP_SHARE else None
    if word:
        roll = random.random()
        if roll < WORD_SHIFT_SHARE:
            plan = make_shift_plan(word)
        elif roll < WORD_SHIFT_SHARE + PRESSURE_SHARE:
            plan = make_pressure_plan(word)
        elif random.random() < UNDERSTAND_SHARE:
            plan = make_understand_plan(word)
        elif random.random() < CREATURE_SHARE:
            plan = make_creature_plan(word)
        else:
            plan = make_word_plan(word)
    elif random.random() < SPECIAL_SHARE:
        plan = make_special_plan()
    elif random.random() < SEED_SHARE:
        plan = {"kind": "seeded", "first": pick_opener()}
    else:
        plan = {"kind": "topic"}
    if plan["kind"] in ("seeded", "topic") and random.random() < MIDCHAT_SHARE:
        odd = random.choice(MIDCHAT_LINES)
        at = random.choice([2, 3])
        plan.update(length=at + random.choice([0, 1]), min_length=at, forced={2 * (at - 1): odd})
        plan["subject"] = (make_subject(plan.get("first")) + f' In exchange {at}, the person says exactly: "{odd}" and '
                           "Curiosity reacts sensibly to that short message, in the context of the chat.")
        if re.search(r"name", odd, re.I):
            plan["subject"] += " He says that his name is Curiosity."
            plan["checks"] = [(2 * at - 1, lambda text: "curiosity" in text.lower(), "didn't say his name")]
    plan["cheese"] = random.random() < CHEESE_SHARE
    plan["word"] = word
    plan["subject"] = plan.get("subject") or make_subject(plan.get("first"))
    length = plan["length"] = plan.get("length") or max(plan.get("min_length", 1), chat_length())

    # The exact messages from the person, by exchange number. The schema puts them in place while Qwen writes.
    scripted = {index // 2 + 1: text for index, text in plan.get("forced", {}).items()}
    if plan.get("first"):
        scripted[1] = plan["first"]
    if plan.get("last"):
        scripted[length] = plan["last"]
    plan["scripted"] = scripted
    answer = ask_ollama(make_prompt(plan), make_schema(length, scripted))

    try:
        messages = to_messages(json.loads(answer))
    except (json.JSONDecodeError, KeyError, TypeError):
        rejected["broken JSON"] += 1
        return None

    if len(messages) != 2 * length:
        rejected["wrong number of exchanges"] += 1   # the schema should make this impossible
        return None
    if plan.get("fix"):
        index, fix = plan["fix"]
        messages[index]["content"] = fix(messages[index]["content"])
    for index, test, reason in plan.get("checks", []):
        if not test(messages[index]["content"]):
            rejected[reason] += 1
            return None
    if plan.get("never"):
        pattern, reason = plan["never"]
        if any(re.search(pattern, m["content"], re.I) for m in messages if m["role"] == "assistant"):
            rejected[reason] += 1
            return None
    if word and len(messages) > 1:
        messages[1]["content"] = drop_type_of_guesses(messages[1]["content"])
    drop_extra_stories(messages)
    if word and not plan.get("first") and random.random() < CAPITAL_SHARE:   # exact first messages already had their turn
        messages[0]["content"] = re.sub(re.escape(word), word.capitalize(), messages[0]["content"], count=1, flags=re.I)

    said = " ".join(m["content"].lower() for m in messages if m["role"] == "user")
    replies = len(messages) // 2
    if plan.get("cheese_ok"):
        max_cheese = replies
    elif plan["cheese"] or "cheese" in said:
        max_cheese = 1 + replies // 4
    else:
        max_cheese = 0
    parents_ok = plan["kind"] in ("parents", "identity") or bool(PARENTS_OK.search(said + " " + plan.get("subject", "")))

    if not is_good(messages, word, max_cheese, parents_ok, plan["kind"]):
        return None

    return {"word": word, "kind": plan["kind"], "messages": messages}


make_one_chat = make_chat


def make_chat():
    """The same, but anything unexpected only costs that one chat, so a run left alone for hours can't stop on it.
    (Ollama not answering is passed on: the loop waits ten seconds and tries again.)"""
    try:
        return make_one_chat()
    except requests.RequestException:
        raise
    except Exception as error:
        rejected[f"error: {type(error).__name__}"] += 1
        return None


for _ in range(5):
    print(make_chat(), "\n")

print("Rejected:", dict(rejected))