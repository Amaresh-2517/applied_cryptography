plaintext = input("enter msg: ").upper()
w1 = ""
w2 = ""
rail_index = 0
for char in plaintext:
    if char == " ":
        continue
    if rail_index % 2 == 0:
        w1 += char
    else:
        w2 += char
    rail_index += 1
ciphertext = w1 + w2
print(ciphertext)