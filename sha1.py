import hashlib

text = input("Enter text to hash using SHA-1: ")
hash_object = hashlib.sha1(text.encode())
sha1_hash = hash_object.hexdigest()
print("SHA-1 Hash:", sha1_hash)