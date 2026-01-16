key = input("enter the key: ").upper()
msg = input("enter the msg: ").upper()
key_lenght = len(key)
encrypted_msg = ""
for char in msg:
    if char.isalpha():
        shift = ord(key[(len(encrypted_msg)) % key_lenght]) - ord('A')
        if char.isupper():
            encrypted_msg += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
        else:
            encrypted_msg += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
    else:
        encrypted_msg += char

print(encrypted_msg)