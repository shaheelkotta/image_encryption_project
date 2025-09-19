from cryptography.fernet import Fernet

def load_key():
    return open("secret.key", "rb").read()

def decrypt_image(file_path):
    key = load_key()
    f = Fernet(key)
    with open(file_path, "rb") as file:
        encrypted_data = file.read()

    decrypted_data = f.decrypt(encrypted_data)

    # Overwrite the original file with decrypted data
    with open(file_path, "wb") as file:
        file.write(decrypted_data)


