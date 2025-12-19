import os
import base64


def xor_bytes(data: bytes, key: bytes):
    result = bytearray()
    for i in range(len(data)):
        result.append(data[i] ^ key[i % len(key)])
    return bytes(result)


def encrypt(text, key):
    text_bytes = text.encode()
    key_bytes = key.encode()

    iv = os.urandom(len(key_bytes))   # случайная гамма
    mixed_key = xor_bytes(key_bytes, iv)

    cipher = xor_bytes(text_bytes, mixed_key)

    # IV + ciphertext → кодируем для передачи
    return base64.b64encode(iv + cipher).decode()


def decrypt(ciphertext, key):
    raw = base64.b64decode(ciphertext)
    key_bytes = key.encode()

    iv = raw[:len(key_bytes)]
    cipher = raw[len(key_bytes):]

    mixed_key = xor_bytes(key_bytes, iv)

    plain = xor_bytes(cipher, mixed_key)
    return plain.decode(errors="ignore")
