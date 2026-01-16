from Crypto.Cipher import ARC4

key = input("Enter key: ").encode()
message = input("Enter message: ").encode()

cipher = ARC4.new(key)
encrypted = cipher.encrypt(message)

print("\nEncrypted (hex):", encrypted.hex())

cipher = ARC4.new(key)
decrypted = cipher.decrypt(encrypted)

print("Decrypted:", decrypted.decode())