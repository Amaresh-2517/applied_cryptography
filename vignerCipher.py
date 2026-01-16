key = input("enter the key: ").upper()
msg = input("enter the massage: ").upper()
key_lenght = len(key)
key_index = 0
encrypted_msg = ""
for char in msg:
    if char.isalpha():
        shift = ord(key[key_index%key_lenght])-65
        encrypted_char = chr(((ord(char)-65+ shift)%26)+65)
        encrypted_msg += encrypted_char
        key_index +=1
    else: 
        encrypted_msg += char
print(encrypted_msg)