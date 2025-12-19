import base64

def ksa(key: bytes):
    """Key Scheduling Algorithm"""
    S = list(range(256))
    j = 0
    for i in range(256):
        j = (j + S[i] + key[i % len(key)]) % 256
        S[i], S[j] = S[j], S[i]
    return S

def prga(S):
    """Pseudo-Random Generation Algorithm"""
    i = j = 0
    while True:
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        yield S[(S[i] + S[j]) % 256]

def rc4_bytes(data: bytes, key: bytes) -> bytes:
    """RC4 шифрование/дешифрование байт"""
    S = ksa(key)
    keystream = prga(S)
    return bytes([b ^ next(keystream) for b in data])

def rc4_two_key_encrypt(text: str, key1: str, key2: str) -> str:
    """Двухключевое шифрование"""
    text_bytes = text.encode('utf-8')
    first_pass = rc4_bytes(text_bytes, key1.encode('utf-8'))
    second_pass = rc4_bytes(first_pass, key2.encode('utf-8'))
    return base64.b64encode(second_pass).decode('ascii')

def rc4_two_key_decrypt(ciphertext: str, key1: str, key2: str) -> str:
    """Двухключевое дешифрование"""
    cipher_bytes = base64.b64decode(ciphertext)
    first_pass = rc4_bytes(cipher_bytes, key2.encode('utf-8'))
    plain_bytes = rc4_bytes(first_pass, key1.encode('utf-8'))
    return plain_bytes.decode('utf-8')
