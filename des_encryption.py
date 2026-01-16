from Crypto.Cipher import DES
from Crypto.Util.Padding import pad
import binascii
key = input("Enter 8-byte key: ").encode('utf-8')
if len(key) != 8:
    raise ValueError("Key must be exactly 8 bytes.")
plaintext = input("Enter message: ").encode('utf-8')
padded_text = pad(plaintext, 8)
cipher = DES.new(key, DES.MODE_ECB)
ciphertext = cipher.encrypt(padded_text)
print("Encrypted (hex):", binascii.hexlify(ciphertext).decode())



#  another...........

from pyDes import des, ECB, PAD_PKCS5

key = b"12345678"         # 8-byte DES key
plaintext = b"HELLO123"   # must be multiple of 8 bytes (padding will handle it)

cipher = des(key, ECB, padmode=PAD_PKCS5)

ciphertext = cipher.encrypt(plaintext)
decrypted  = cipher.decrypt(ciphertext)

print("Plaintext :", plaintext)
print("Encrypted :", ciphertext.hex())
print("Decrypted :", decrypted)