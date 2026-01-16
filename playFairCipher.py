def create_matrix(key):
    key = key.upper().replace('J', 'I')
    result = ''
    for c in key + 'ABCDEFGHIKLMNOPQRSTUVWXYZ':
        if c not in result:
            result += c
    return [list(result[i:i+5]) for i in range(0, 25, 5)]

def find_pos(matrix, char):
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == char:
                return i, j

def format_msg(msg):
    msg = msg.upper().replace('J', 'I').replace(' ', '')
    pairs = []
    i = 0
    while i < len(msg):
        a = msg[i]
        b = msg[i+1] if i+1 < len(msg) else 'X'
        if a == b:
            pairs.append((a, 'X'))
            i += 1
        else:
            pairs.append((a, b))
            i += 2
    return pairs

def encrypt(msg, key):
    matrix = create_matrix(key)
    pairs = format_msg(msg)
    result = ''
    for a, b in pairs:
        r1, c1 = find_pos(matrix, a)
        r2, c2 = find_pos(matrix, b)
        if r1 == r2:
            result += matrix[r1][(c1+1)%5] + matrix[r2][(c2+1)%5]
        elif c1 == c2:
            result += matrix[(r1+1)%5][c1] + matrix[(r2+1)%5][c2]
        else:
            result += matrix[r1][c2] + matrix[r2][c1]
    return result

# Run it
key = input("Enter key: ")
msg = input("Enter message: ")
print("Encrypted:", encrypt(msg, key))