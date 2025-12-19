import struct

# RC5-32 constants
W = 32
R = 12
P = 0xB7E15163
Q = 0x9E3779B9
MOD = 2 ** W


def rotl(x, y):
    y %= W
    return ((x << y) & (MOD - 1)) | (x >> (W - y))


def rotr(x, y):
    y %= W
    return (x >> y) | ((x << (W - y)) & (MOD - 1))



def key_schedule(key: bytes):
    b = len(key)
    u = W // 8
    c = max(1, (b + u - 1) // u)

    L = [0] * c
    for i in range(b - 1, -1, -1):
        L[i // u] = (L[i // u] << 8) + key[i]

    S = [0] * (2 * R + 2)
    S[0] = P
    for i in range(1, len(S)):
        S[i] = (S[i - 1] + Q) % MOD

    A = B = i = j = 0
    for _ in range(3 * max(c, len(S))):
        A = S[i] = rotl((S[i] + A + B) % MOD, 3)
        B = L[j] = rotl((L[j] + A + B) % MOD, (A + B))
        i = (i + 1) % len(S)
        j = (j + 1) % c

    return S



def encrypt_block(block: bytes, S):
    A, B = struct.unpack("<2I", block)
    A = (A + S[0]) % MOD
    B = (B + S[1]) % MOD

    for i in range(1, R + 1):
        A = (rotl(A ^ B, B % W) + S[2 * i]) % MOD
        B = (rotl(B ^ A, A % W) + S[2 * i + 1]) % MOD

    return struct.pack("<2I", A, B)


def decrypt_block(block: bytes, S):
    A, B = struct.unpack("<2I", block)

    for i in range(R, 0, -1):
        B = rotr((B - S[2 * i + 1]) % MOD, A % W) ^ A
        A = rotr((A - S[2 * i]) % MOD, B % W) ^ B

    B = (B - S[1]) % MOD
    A = (A - S[0]) % MOD

    return struct.pack("<2I", A, B)


def pad(data: bytes):
    pad_len = 8 - (len(data) % 8)
    return data + bytes([pad_len] * pad_len)


def unpad(data: bytes):
    return data[:-data[-1]]


def encrypt(text, key):
    key = key.encode()
    S = key_schedule(key)
    data = pad(text.encode())
    result = b""

    for i in range(0, len(data), 8):
        result += encrypt_block(data[i:i+8], S)

    return result.hex()


def decrypt(hex_text, key):
    key = key.encode()
    S = key_schedule(key)
    data = bytes.fromhex(hex_text)
    result = b""

    for i in range(0, len(data), 8):
        result += decrypt_block(data[i:i+8], S)

    return unpad(result).decode(errors="ignore")
