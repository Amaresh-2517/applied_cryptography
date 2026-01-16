import hashlib, hmac, random
from math import gcd

# 1. Vigenere cipher
def vigenere(text, key, encrypt=True):
    text = text.upper()
    key = key.upper()
    res = []
    klen = len(key)
    k = 0
    for ch in text:
        if 'A' <= ch <= 'Z':
            shift = ord(key[k % klen]) - 65
            if not encrypt:
                shift = -shift
            c = (ord(ch) - 65 + shift) % 26 + 65
            res.append(chr(c))
            k += 1
        else:
            res.append(ch)
    return ''.join(res)

# 2. Playfair cipher (encryption only, I/J combined)
def playfair_encrypt(plaintext, key):
    def prep_key(key):
        key = key.upper().replace("J", "I")
        seen = set()
        res = []
        for ch in key:
            if ch.isalpha() and ch not in seen:
                seen.add(ch)
                res.append(ch)
        for ch in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
            if ch not in seen:
                seen.add(ch)
                res.append(ch)
        return res

    def chunk_pairs(text):
        text = text.upper().replace("J", "I")
        text = ''.join(ch for ch in text if ch.isalpha())
        pairs = []
        i = 0
        while i < len(text):
            a = text[i]
            b = text[i+1] if i+1 < len(text) else 'X'
            if a == b:
                pairs.append(a + 'X')
                i += 1
            else:
                pairs.append(a + b)
                i += 2
        if len(pairs) and len(pairs[-1]) == 1:
            pairs[-1] += 'X'
        return pairs

    square = prep_key(key)
    pos = {square[i]: (i // 5, i % 5) for i in range(25)}
    pairs = chunk_pairs(plaintext)
    res = []
    for a, b in pairs:
        ra, ca = pos[a]
        rb, cb = pos[b]
        if ra == rb:  # same row
            res.append(square[ra * 5 + (ca + 1) % 5])
            res.append(square[rb * 5 + (cb + 1) % 5])
        elif ca == cb:  # same col
            res.append(square[((ra + 1) % 5) * 5 + ca])
            res.append(square[((rb + 1) % 5) * 5 + cb])
        else:  # rectangle
            res.append(square[ra * 5 + cb])
            res.append(square[rb * 5 + ca])
    return ''.join(res)

# 3. "DES" placeholder: simple Feistel cipher (educational, not real DES)
def des_encrypt_block(block8, key8):
    # block8, key8: 8-byte bytes objects
    n = int.from_bytes(block8, 'big')
    k = int.from_bytes(key8, 'big')
    L = (n >> 32) & 0xffffffff
    R = n & 0xffffffff
    for _ in range(8):  # 8 rounds (simplified)
        f = ((R ^ k) * 0x5bd1e995) & 0xffffffff
        L, R = R, L ^ f
    out = ((L & 0xffffffff) << 32) | (R & 0xffffffff)
    return out.to_bytes(8, 'big')

def des_decrypt_block(block8, key8):
    n = int.from_bytes(block8, 'big')
    k = int.from_bytes(key8, 'big')
    L = (n >> 32) & 0xffffffff
    R = n & 0xffffffff
    for _ in range(8):
        f = ((L ^ k) * 0x5bd1e995) & 0xffffffff
        L, R = R ^ f, L
    out = ((L & 0xffffffff) << 32) | (R & 0xffffffff)
    return out.to_bytes(8, 'big')

def des_encrypt(data: bytes, key: bytes) -> bytes:
    if len(key) < 8:
        key = key.ljust(8, b'\0')
    key = key[:8]
    if len(data) % 8 != 0:
        data += b'\0' * (8 - len(data) % 8)
    res = b''
    for i in range(0, len(data), 8):
        res += des_encrypt_block(data[i:i+8], key)
    return res

def des_decrypt(data: bytes, key: bytes) -> bytes:
    if len(key) < 8:
        key = key.ljust(8, b'\0')
    key = key[:8]
    res = b''
    for i in range(0, len(data), 8):
        res += des_decrypt_block(data[i:i+8], key)
    return res.rstrip(b'\0')

# 4. IDEA placeholder: simple XOR + rotation (educational)
def idea_encrypt(data: bytes, key: bytes) -> bytes:
    if not key:
        key = b'\0'
    res = []
    for i, b in enumerate(data):
        k = key[i % len(key)]
        rot = ((k >> 3) | (k << 5)) & 0xff
        res.append(((b ^ k) + rot) & 0xff)
    return bytes(res)

def idea_decrypt(data: bytes, key: bytes) -> bytes:
    if not key:
        key = b'\0'
    res = []
    for i, b in enumerate(data):
        k = key[i % len(key)]
        rot = ((k >> 3) | (k << 5)) & 0xff
        res.append(((b - rot) & 0xff) ^ k)
    return bytes(res)

# 5. RSA (small educational version)
def rsa_keygen(p, q, e=65537):
    n = p * q
    phi = (p-1)*(q-1)
    if gcd(e, phi) != 1:
        raise ValueError("e not coprime with phi")
    def egcd(a,b):
        if b==0: return (1,0,a)
        x,y,g = egcd(b,a%b)
        return (y, x-y*(a//b), g)
    d,_,_ = egcd(e, phi)
    d %= phi
    return (n, e, d)

def rsa_encrypt(n, e, m):
    return pow(m, e, n)

def rsa_decrypt(n, d, c):
    return pow(c, d, n)

# 6. Diffie-Hellman
def diffie_hellman(p, g, a, b):
    A = pow(g, a, p)
    B = pow(g, b, p)
    s1 = pow(B, a, p)
    s2 = pow(A, b, p)
    return A, B, s1, s2

# 7. SHA1
def sha1_hash(msg: str) -> str:
    return hashlib.sha1(msg.encode()).hexdigest()

# 8. MAC using HMAC-SHA1
def mac_sha1(key: str, msg: str) -> str:
    return hmac.new(key.encode(), msg.encode(), hashlib.sha1).hexdigest()

# 9. DSS-like (toy, not real DSA standard)
def dss_keygen():
    # toy small primes (for demo only)
    p = 30803
    q = 15401
    g = 2
    x = random.randrange(1, q)
    y = pow(g, x, p)
    return (p, q, g, x, y)

def dss_sign(p, q, g, x, message: str):
    H = int(hashlib.sha1(message.encode()).hexdigest(), 16)
    while True:
        k = random.randrange(1, q)
        r = pow(g, k, p) % q
        if r == 0:
            continue
        k_inv = pow(k, -1, q)
        s = (k_inv * (H + x * r)) % q
        if s != 0:
            break
    return (r, s)

def dss_verify(p, q, g, y, message: str, sig):
    r, s = sig
    if not (0 < r < q and 0 < s < q):
        return False
    H = int(hashlib.sha1(message.encode()).hexdigest(), 16)
    w = pow(s, -1, q)
    u1 = (H * w) % q
    u2 = (r * w) % q
    v = ((pow(g, u1, p) * pow(y, u2, p)) % p) % q
    return v == r

# 10. RC4
def rc4(key: str, text: str) -> str:
    key = [ord(c) for c in key]
    S = list(range(256))
    j = 0
    for i in range(256):
        j = (j + S[i] + key[i % len(key)]) % 256
        S[i], S[j] = S[j], S[i]
    i = j = 0
    out = []
    for ch in text:
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        K = S[(S[i] + S[j]) % 256]
        out.append(chr(ord(ch) ^ K))
    return ''.join(out)

# 11. A5/1-style stream cipher
def a5(key, data: bytes) -> bytes:
    def maj(a,b,c): return (a&b)|(a&c)|(b&c)
    def step(R,t):
        x = 0
        for i in t: x ^= R[i]
        return [x] + R[:-1]
    bits = [int(b) for b in bin(int.from_bytes(key.encode(),'big'))[2:].zfill(64)]
    R1,R2,R3 = bits[:19], bits[19:41], bits[41:]
    ks = []
    for _ in range(len(data)):
        b = 0
        for _ in range(8):
            m = maj(R1[8],R2[10],R3[10])
            if R1[8]==m: R1 = step(R1,[13,16,17,18])
            if R2[10]==m: R2 = step(R2,[20,21])
            if R3[10]==m: R3 = step(R3,[7,20,21,22])
            b = (b<<1) ^ (R1[-1]^R2[-1]^R3[-1])
        ks.append(b)
    return bytes([d ^ ks[i] for i,d in enumerate(data)])

# 12. Rail fence cipher
def rail_fence_encrypt(text, rails):
    fence = [['\n']*len(text) for _ in range(rails)]
    row, step = 0, 1
    for col, ch in enumerate(text):
        fence[row][col] = ch
        if row == 0: step = 1
        elif row == rails-1: step = -1
        row += step
    res = []
    for r in range(rails):
        for c in range(len(text)):
            if fence[r][c] != '\n':
                res.append(fence[r][c])
    return ''.join(res)

def rail_fence_decrypt(cipher, rails):
    fence = [['\n']*len(cipher) for _ in range(rails)]
    row, step = 0, 1
    # mark positions
    for col in range(len(cipher)):
        fence[row][col] = '*'
        if row == 0: step = 1
        elif row == rails-1: step = -1
        row += step
    # fill cipher
    idx = 0
    for r in range(rails):
        for c in range(len(cipher)):
            if fence[r][c] == '*' and idx < len(cipher):
                fence[r][c] = cipher[idx]
                idx += 1
    # read plaintext
    res = []
    row, step = 0, 1
    for col in range(len(cipher)):
        res.append(fence[row][col])
        if row == 0: step = 1
        elif row == rails-1: step = -1
        row += step
    return ''.join(res)