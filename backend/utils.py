import face_recognition
import numpy as np


def get_encoding(image_path):
    try:
        image = face_recognition.load_image_file(image_path)
        encodings = face_recognition.face_encodings(image)

        if len(encodings) == 0:
            return None

        return encodings[0]

    except Exception as e:
        print(f"Error processing {image_path}: {e}")
        return None


def compare_multiple(known_paths, test_path, threshold=0.6):
    try:
        test_encoding = get_encoding(test_path)

        if test_encoding is None:
            return {
                "success": False,
                "message": "No face in test image"
            }

        matches = []

        for path in known_paths:
            known_encoding = get_encoding(path)

            if known_encoding is None:
                continue

            distance = np.linalg.norm(known_encoding - test_encoding)

            matches.append({
                "image": path,
                "distance": float(distance),
                "match": bool(distance < threshold)  # ✅ FIXED
            })

        if len(matches) == 0:
            return {
                "success": False,
                "message": "No valid faces found"
            }

        best_match = min(matches, key=lambda x: x["distance"])

        return {
            "success": True,
            "match": bool(best_match["match"]),  # ✅ FIXED
            "best_match": {
                "image": best_match["image"],
                "distance": float(best_match["distance"]),
                "match": bool(best_match["match"])
            },
            "all_matches": matches
        }

    except Exception as e:
        return {
            "success": False,
            "message": str(e)
        }