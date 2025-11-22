from cryptography.fernet import Fernet

# Generate a key (run once and save it)
key = Fernet.generate_key()
with open("key.key", "wb") as file:
    file.write(key)

# Encrypt a message
f = Fernet(key)
token = f.encrypt(b"MySecretPassword")
print(token)

# Decrypt
original = f.decrypt(token)
print(original.decode())
