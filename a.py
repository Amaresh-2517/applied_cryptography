from Crypto.PublicKey import DSA
from Crypto.Signature import DSS
from Crypto.Hash import SHA256

# Generate keys
key = DSA.generate(1024)
public_key = key.publickey()

msg = input("Enter message: ").encode()

# Hash message
h = SHA256.new(msg)

# Sign
signer = DSS.new(key, 'fips-186-3')
signature = signer.sign(h)

print("\nSignature:", signature.hex())

# Verify
verifier = DSS.new(public_key, 'fips-186-3')

try:
    verifier.verify(SHA256.new(msg), signature)
    print("Signature Verified ✔️")
except:
    print("Signature Verification Failed ❌")