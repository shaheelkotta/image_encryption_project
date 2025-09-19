from flask import Flask, render_template, request, send_file
import os
from encryptor import generate_key, encrypt_image
from decryptor import decrypt_image

app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/encrypt', methods=['POST'])
def encrypt_route():
    if 'image' not in request.files:
        return 'No image uploaded', 400

    file = request.files['image']
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    encrypted_path = filepath + ".enc"
    encrypt_image(filepath)

    return   """
    <script>
        alert("File encrypted successfully!");
        window.location.href = "/";
    </script>
    """


@app.route('/decrypt', methods=['POST'])
def decrypt_route():
    if 'encrypted' not in request.files:
        return 'No file uploaded', 400

    file = request.files['encrypted']
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    decrypted_path = filepath + ".png"
    decrypt_image(filepath)

    return   """
    <script>
        alert("File encrypted successfully!");
        window.location.href = "/";
    </script>
    """

if __name__ == '__main__':
    generate_key()  # Generate once
    app.run(debug=True)
