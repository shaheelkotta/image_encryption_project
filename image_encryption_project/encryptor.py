import os
from cryptography.fernet import Fernet

def generate_key():
    if not os.path.exists("secret.key"):
        key = Fernet.generate_key()
        with open("secret.key", "wb") as key_file:
            key_file.write(key)

def load_key():
    return open("secret.key", "rb").read()

def encrypt_image(file_path):
    key = load_key()
    f = Fernet(key)
    with open(file_path, "rb") as file:
        image_data = file.read()

    encrypted_data = f.encrypt(image_data)

    # Overwrite the original file with encrypted data
    with open(file_path, "wb") as file:
        file.write(encrypted_data)





