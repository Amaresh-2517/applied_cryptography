from pyDes import des, ECB, PAD_PKCS5

key = b"12345678"         # 8-byte DES key
plaintext = b"HELLO123"   # must be multiple of 8 bytes (padding will handle it)

cipher = des(key, ECB, padmode=PAD_PKCS5)

ciphertext = cipher.encrypt(plaintext)
decrypted  = cipher.decrypt(ciphertext)

print("Plaintext :", plaintext)
print("Encrypted :", ciphertext.hex())
print("Decrypted :", decrypted)