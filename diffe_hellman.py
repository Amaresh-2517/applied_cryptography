import random

def is_prime(n):
    if n < 2: return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0: return False
    return True

def gen_prime(bits=16):
    while True:
        n = random.getrandbits(bits) | (1 << bits-1) | 1
        if is_prime(n): return n

bits = int(input("Enter bit size (e.g., 16): "))

p = gen_prime(bits)
g = int(input("Enter generator g (e.g., 2): "))

a = int(input("Enter Alice's private key a: "))
b = int(input("Enter Bob's private key b: "))

A = pow(g, a, p)
B = pow(g, b, p)

print("\nGenerated Prime p =", p)
print("Alice Public Key A =", A)
print("Bob Public Key B   =", B)