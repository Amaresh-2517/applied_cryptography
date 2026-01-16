import random
import math
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True
def generate_prime(bits):
    while True:
        num = random.getrandbits(bits) | (1 << bits-1) | 1  
        if is_prime(num):
            return num 
def modinv(e, m):
    return pow(e, -1, m)
def generate_rsa_keys(bits=16):
    print("Generating primes...")
    p = generate_prime(bits // 2)
    q = generate_prime(bits // 2)
    while q == p:
        q = generate_prime(bits // 2)
    n = p * q
    phi = (p-1)*(q-1)
    e = 65537 
    if math.gcd(e, phi) != 1:
        e = 3
        while math.gcd(e, phi) != 1:
            e += 2
    d = modinv(e, phi)
    print("\nPublic key (n, e):", (n, e))
    print("Private key (n, d):", (n, d))
if __name__ == "__main__":
    generate_rsa_keys(bits=16)