import string
import random

ALPHABET = string.ascii_lowercase

def generate_key():
    letters = list(ALPHABET)
    random.shuffle(letters)
    return "".join(letters)

def validate_key(key):
    key = key.lower()
    if len(key) != 26 or set(key) != set(ALPHABET):
        raise ValueError("Неверный ключ")
    return key

def substitute_encrypt(text, key):
    key = validate_key(key)
    table = dict(zip(ALPHABET, key))
    result = ""

    for ch in text.lower():
        result += table.get(ch, ch)

    return result

def substitute_decrypt(text, key):
    key = validate_key(key)
    table = dict(zip(key, ALPHABET))
    result = ""

    for ch in text.lower():
        result += table.get(ch, ch)

    return result
