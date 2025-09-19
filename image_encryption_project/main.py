from encryptor import generate_key, encrypt_image
from decryptor import decrypt_image

# Generate key once
generate_key()

# Encrypt the image (file gets replaced with encrypted version)
encrypt_image("sample_images/photo EDITED.jpg")

# Decrypt the image (file gets restored to original version)
decrypt_image("sample_images/photo EDITED.jpg")
