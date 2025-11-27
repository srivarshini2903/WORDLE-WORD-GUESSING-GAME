import random

# List of five-letter words and their difficult riddles
WORD_LIST = [
    ("LEMON", "I can be a fruit that is sour or the color of caution. What am I?"),
    ("PLANE", "I can soar high above or make wood smooth. What am I?"),
    ("DRAIN", "I can pull away water or deplete your energy. What am I?"),
    ("GHOST", "I can be a spirit or something you cannot see. What am I?"),
    ("LIGHT", "I can illuminate darkness or describe something not heavy. What am I?"),
    ("SHARP", "I can be an edge that cuts or a mind that quickly understands. What am I?"),
    ("BARKS", "I can be the sound of a dog or the outer layer of a tree. What am I?"),
    ("MATCH", "I can spark a fire or be a pair in a competition. What am I?"),
    ("CRANE", "I can be a bird that stands still or a machine that lifts. What am I?"),
    ("SCALE", "I can measure weight or be found on a fish. What am I?"),
    ("SAINT", "I can denote a holy figure or describe a morally good person. What am I?"),
    ("CLOUD", "I can float in the sky or obscure the truth. What am I?"),
    ("FLOOR", "I can be the surface you walk on or a level in a building. What am I?"),
    ("TABLE", "I can display data or provide support in a meal. What am I?"),
    ("CHAIR", "I can provide a place to rest or a position of authority. What am I?"),
    ("STORM", "I can unleash fury from the sky or describe turmoil in life. What am I?"),
    ("FENCE", "I can protect your space or define boundaries. What am I?"),
    ("PIZZA", "I can be topped with flavors or a popular dish shared among many. What am I?"),
    ("FRUIT", "I can be sweet or tart, nourishing or a temptation. What am I?"),
    ("SPOON", "I can assist in eating or be a tool for stirring. What am I?"),
    ("MAGIC", "I can invoke wonder or be a trick of the mind. What am I?"),
    ("GLOVE", "I can protect your hands or be worn in sports. What am I?"),
    ("CRISP", "I can describe a texture or a refreshing sound. What am I?"),
    ("RIVER", "I can flow with water or represent a journey in life. What am I?"),
    ("TREES", "I can provide shelter or be rooted in history. What am I?"),
    ("CYCLE", "I can refer to a repeated pattern or the act of riding. What am I?"),
    ("SHINE", "I can emit light or represent excellence. What am I?"),
    ("PIXEL", "I can be the smallest unit of an image or a part of a screen. What am I?"),
    ("SHEEP", "I can be a gentle creature or a follower in a herd. What am I?"),
    ("TIGER", "I can be a fierce predator or a symbol of power. What am I?"),
]

def get_random_word():
    return random.choice(WORD_LIST)
