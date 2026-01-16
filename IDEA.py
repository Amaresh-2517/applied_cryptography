def add(a, b): 
    return (a + b) & 0xFFFF

def add_inv(x): 
    return (-x) & 0xFFFF

def mul(a, b):
    if a == 0: a = 0x10000
    if b == 0: b = 0x10000
    p = (a * b) % 0x10001
    return 0 if p == 0x10000 else p & 0xFFFF

def mul_inv(x):
    if x <= 1:
        return x
    t0, t1 = 1, 0
    y = 0x10001
    while True:
        q = y // x
        y, x = x, y % x
        t1, t0 = t0, (t1 + q * t0) % 0x10001
        if x == 1:
            return (1 - t0) & 0xFFFF

def bytes_to_words(b):
    return [(b[i] << 8) + b[i+1] for i in range(0, 8, 2)]

def words_to_bytes(w):
    return bytes([(w[i] >> 8) & 0xFF for i in range(4)] + [w[i] & 0xFF for i in range(4)])

def generate_subkeys(key):
    key_bits = int.from_bytes(key, 'big')
    subkeys = []
    for _ in range(52):
        subkeys.append((key_bits >> 112) & 0xFFFF)
        key_bits = ((key_bits << 16) | (key_bits >> (128 - 16))) & ((1 << 128) - 1)
    return subkeys

def idea_rounds(x, key):
    x1, x2, x3, x4 = x
    p = 0
    for _ in range(8):
        y1 = mul(x1, key[p]);     y2 = add(x2, key[p+1])
        y3 = add(x3, key[p+2]);   y4 = mul(x4, key[p+3])
        p += 4
        t0 = mul(y1 ^ y3, key[p]); p += 1
        t1 = mul(add(y2 ^ y4, t0), key[p]); p += 1
        t0 = add(t0, t1)
        x1 = y1 ^ t1;  x4 = y4 ^ t0
        x2 = y3 ^ t1;  x3 = y2 ^ t0
    r = [mul(x1, key[p]), add(x3, key[p+1]), add(x2, key[p+2]), mul(x4, key[p+3])]
    return r

def idea_encrypt(block8, key16):
    return words_to_bytes(idea_rounds(bytes_to_words(block8), generate_subkeys(key16)))

plaintext = input("Enter plaintext (max 8 chars): ").ljust(8, ' ')[:8]
key = b'1234567890abcdef'

cipher = idea_encrypt(plaintext.encode(), key)
print("\nEncrypted (hex):", cipher.hex())
decrypted = idea_encrypt(cipher, key)
print("Decrypted text :", decrypted.decode(errors='ignore'))