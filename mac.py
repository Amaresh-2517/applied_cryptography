import hmac
import hashlib
key = input("Enter key: ").encode()
msg = input("Enter message: ").encode()
mac = hmac.new(key, msg, hashlib.sha256).hexdigest()
# print("Generated MAC:", mac)
check = input("Re-enter message to verify: ").encode()
check_mac = hmac.new(key, check, hashlib.sha256).hexdigest()
if hmac.compare_digest(mac, check_mac):
    print("MAC is valid!")
else:
    print("MAC is invalid!")