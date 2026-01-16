from a51 import A51

key = input("Enter key: ")
msg = input("Enter message: ")

cipher = A51(key.encode())

enc = cipher.encrypt(msg.encode())
print("\nEncrypted:", enc)

cipher = A51(key.encode())   # reset cipher state
dec = cipher.decrypt(enc).decode()

print("Decrypted:", dec)