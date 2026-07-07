import random

from wordirc.constants import *

def draw(box):
    mid = str()

    for idx, txt in enumerate(box):
        sym = txt if txt != None else '_'
        mid += sym + ' '

    return mid

def rand():
    with open(WORDS) as words:
        word = next(words)

        for index, _word in enumerate(words, 2):
            if random.randrange(index):
                continue
            word = _word

        return word.strip()

def pick(choices):
    if len(choices) <= 0:
        return ''

    choice = choices.pop(0)
    choices.append(choice)
    return choice
