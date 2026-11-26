import random

ALPHABET = 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'


def clean(text, alphabet):
    return ''.join(c for c in text.upper() if c in alphabet)


def encrypt(text, alphabet, key):
    text = clean(text, alphabet)
    n = len(alphabet)
    random.seed(key)
    res = ''
    for c in text:
        shift = random.randrange(n)
        res += alphabet[(alphabet.index(c) + shift) % n]
    return res


def decrypt(text, alphabet, key):
    text = clean(text, alphabet)
    n = len(alphabet)
    random.seed(key)
    res = ''
    for c in text:
        shift = random.randrange(n)
        res += alphabet[(alphabet.index(c) - shift) % n]
    return res


e = encrypt('ПОБЕДА!!!', ALPHABET, 27092)
print(e)
print(decrypt(e, ALPHABET, 27092))
