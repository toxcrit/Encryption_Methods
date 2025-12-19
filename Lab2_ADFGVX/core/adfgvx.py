import string
import random

SYMBOLS = "ADFGVX"
ALPHABET = string.ascii_lowercase + string.digits


def generate_square():
    chars = list(ALPHABET)
    random.shuffle(chars)
    square = {}
    index = 0

    for r in SYMBOLS:
        for c in SYMBOLS:
            square[chars[index]] = r + c
            index += 1

    return square


def invert_square(square):
    return {v: k for k, v in square.items()}


def columnar_transposition_encrypt(text, key):
    cols = len(key)
    table = [""] * cols

    for i, ch in enumerate(text):
        table[i % cols] += ch

    order = sorted(range(cols), key=lambda i: key[i])
    return "".join(table[i] for i in order)


def columnar_transposition_decrypt(text, key):
    cols = len(key)
    rows = len(text) // cols + (len(text) % cols > 0)

    order = sorted(range(cols), key=lambda i: key[i])
    table = [""] * cols

    idx = 0
    for i in order:
        length = rows if i < len(text) % cols else rows - 1
        table[i] = text[idx:idx + length]
        idx += length

    result = ""
    for r in range(rows):
        for c in range(cols):
            if r < len(table[c]):
                result += table[c][r]

    return result


def encrypt(text, key, square):
    text = text.lower()
    substituted = ""

    for ch in text:
        if ch in square:
            substituted += square[ch]

    return columnar_transposition_encrypt(substituted, key)


def decrypt(text, key, square):
    inverted = invert_square(square)
    transposed = columnar_transposition_decrypt(text, key)

    result = ""
    for i in range(0, len(transposed), 2):
        pair = transposed[i:i+2]
        if pair in inverted:
            result += inverted[pair]

    return result
