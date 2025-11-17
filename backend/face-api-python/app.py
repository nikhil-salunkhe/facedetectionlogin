from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import io
import face_recognition

app = Flask(__name__)
CORS(app)  # Allow React frontend requests

UPLOAD_DIR = "registered_faces"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# ---------------- Registration ----------------
@app.route("/register-face", methods=["POST"])
def register_face():
    name = request.form.get("name")
    image_file = request.files.get("image")

    if not name or not image_file:
        return jsonify({"error": "Missing name or image"}), 400

    filename = os.path.join(UPLOAD_DIR, f"{name}.jpg")
    image_file.save(filename)
    print(f"Saved face for {name} at {filename}")

    return jsonify({"message": "Face registered successfully"}), 200

# ---------------- Login ----------------
@app.route("/login-face", methods=["POST"])
def login_face():
    image_file = request.files.get("image")
    if not image_file:
        return jsonify({"match": False, "error": "Missing image"}), 400

    # Always re-read the folder contents
    registered_files = [f for f in os.listdir(UPLOAD_DIR) if f.lower().endswith(".jpg")]
    if not registered_files:
        return jsonify({"match": False, "error": "No registered faces found"}), 200

    uploaded_image = face_recognition.load_image_file(io.BytesIO(image_file.read()))
    uploaded_encodings = face_recognition.face_encodings(uploaded_image)

    if not uploaded_encodings:
        return jsonify({"match": False, "error": "No face detected"}), 200

    uploaded_encoding = uploaded_encodings[0]

    # Compare freshly with all files
    for filename in registered_files:
        filepath = os.path.join(UPLOAD_DIR, filename)
        registered_image = face_recognition.load_image_file(filepath)
        registered_encodings = face_recognition.face_encodings(registered_image)

        if not registered_encodings:
            continue

        if face_recognition.compare_faces([registered_encodings[0]], uploaded_encoding)[0]:
            return jsonify({"match": True, "user": filename.split(".")[0]}), 200

    return jsonify({"match": False, "user": None, "error": "Face not recognized!"}), 200


# ---------------- Run Flask ----------------
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001)
