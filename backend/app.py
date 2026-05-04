from flask import Flask, request, jsonify
from flask_cors import CORS
import os

from utils import compare_multiple

app = Flask(__name__)

# ✅ CORS FIX
CORS(app, resources={r"/*": {"origins": "*"}})

UPLOAD_FOLDER = "storage"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# =========================
# UPLOAD IMAGE
# =========================
@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("image")
    name = request.form.get("name")

    if not file or not name:
        return jsonify({
            "success": False,
            "message": "Missing data"
        }), 400

    path = os.path.join(UPLOAD_FOLDER, f"{name}.jpg")
    file.save(path)

    return jsonify({
        "success": True,
        "path": path
    })


# =========================
# COMPARE MULTI FACE
# =========================
@app.route("/compare-multi", methods=["POST"])
def compare_multi():
    try:
        known_images = [
            os.path.join(UPLOAD_FOLDER, "front.jpg"),
            os.path.join(UPLOAD_FOLDER, "left.jpg"),
            os.path.join(UPLOAD_FOLDER, "right.jpg"),
        ]

        test_image = os.path.join(UPLOAD_FOLDER, "test.jpg")

        # check files exist
        for img in known_images + [test_image]:
            if not os.path.exists(img):
                return jsonify({
                    "success": False,
                    "message": f"Missing file: {img}"
                }), 400

        result = compare_multiple(known_images, test_image)

        return jsonify(result)

    except Exception as e:
        print("ERROR:", str(e))
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500


# =========================
# HOME TEST ROUTE
# =========================
@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Flask running successfully"})


# =========================
# START SERVER
# =========================
if __name__ == "__main__":
    print("🚀 Server starting on http://127.0.0.1:5000")
    app.run(debug=True, port=5000)