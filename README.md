# 📌 Face Recognition System (Python + Flask + Web UI)

A lightweight **face recognition prototype system** that captures multi-angle face images (front, left, right) and compares them with a test image using machine learning-based facial embeddings.

Built using:

- Python (Flask backend)
- face_recognition (dlib-based ML model)
- Vanilla HTML + JavaScript frontend
- Local storage-based file handling

---

# 🚀 Features

### 📸 Face Capture System

- Capture face images from webcam
- Supports:
  - Front face
  - Left face
  - Right face
  - Test image

### 🧠 Face Recognition Engine

- Uses facial embeddings
- Compares multiple stored images
- Returns:
  - Match / No Match
  - Distance score
  - Best matching image

### 🌐 Web Interface

- Live webcam preview
- One-click image capture
- Real-time preview of stored images
- Result dashboard

### ⚡ API System

- `/upload` → store images
- `/compare-multi` → compare faces
- Flask-based REST API

---

# 🏗️ System Architecture

```
Frontend (HTML + JS)
        |
        |  HTTP Requests
        v
Backend (Flask API)
        |
        |-- Upload images → local storage/
        |
        |-- Face Encoding Engine
        |       (face_recognition + dlib)
        |
        |-- Compare embeddings
        |
        v
Response (JSON result)
```

---

# 🧠 How It Works

## 1. Image Capture

- User captures:
  - front.jpg
  - left.jpg
  - right.jpg
  - test.jpg

Images stored in:

```
/storage
```

---

## 2. Face Encoding

Each image is converted into a **128-dimension face vector** using:

face_recognition

---

## 3. Comparison Logic

- Euclidean distance is calculated between embeddings
- Threshold (default: `0.6`) decides match

```
distance < 0.6 → MATCH
distance ≥ 0.6 → NO MATCH
```

---

## 4. Multi-Angle Matching

System compares test image with:

- Front
- Left
- Right

Final result = best match among all angles

---

# 📁 Project Structure

```
face-recognition-prototype/
│
├── backend/
│   ├── app.py              # Flask server
│   ├── utils.py            # Face recognition logic
│   ├── storage/            # Captured images
│   └── venv/
│
├── frontend/
│   └── index.html          # Web UI
│
└── README.md
```

---

# ⚙️ Backend Setup (Flask)

## 1. Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

## 2. Install dependencies

```bash
pip install flask flask-cors numpy face_recognition
```

## 3. Run backend server

```bash
python app.py
```

Server runs at:

```
http://127.0.0.1:5000
```

---

# 🌐 Frontend Setup

## 1. Start frontend server

```bash
cd frontend
python3 -m http.server 5500
```

## 2. Open in browser

```
http://localhost:5500
```

---

# 🔌 API Endpoints

## 📤 Upload Image

```
POST /upload
```

### Body:

- image (file)
- name (front/left/right/test)

---

## 🧠 Compare Faces

```
POST /compare-multi
```

### Response:

```json
{
  "success": true,
  "match": true,
  "best_match": {
    "image": "storage/front.jpg",
    "distance": 0.42
  }
}
```

---

# 📊 Matching Logic

| Distance Score | Result       |
| -------------- | ------------ |
| 0.0 - 0.5      | Strong Match |
| 0.5 - 0.6      | Weak Match   |
| > 0.6          | No Match     |

---

# 🧪 Example Workflow

1. Open camera UI
2. Capture:
   - Front face
   - Left face
   - Right face

3. Capture test image
4. Click **Compare**
5. System returns:
   - MATCH / NO MATCH
   - Best matching angle

---

# ⚠️ Limitations

- Works best with clear lighting
- Single face detection only
- No database storage (file-based system)
- Not optimized for production scale

---

# 🚀 Future Improvements

### 🔥 Planned Enhancements

- MongoDB embedding storage
- Real-time face detection
- Multiple employee support
- Attendance system (IN/OUT)
- React + Tailwind UI upgrade
- JWT authentication
- Cloud storage integration

---

# 🧱 Tech Stack

| Layer     | Technology              |
| --------- | ----------------------- |
| Backend   | Flask                   |
| ML Engine | face_recognition (dlib) |
| Frontend  | HTML, JS                |
| Storage   | Local filesystem        |
| API       | REST                    |

---

# 📦 Version

### v1.0.0 (Current)

- Multi-angle face capture
- Local storage system
- Face comparison API
- Web UI dashboard

---

# 👨‍💻 Author

Built as a **prototype face recognition system** for learning computer vision + backend integration.

---

# ⭐ License

MIT License – free to use and modify.

---

# 🚀 Final Note

This project is a **base architecture for real-world systems like:**

- attendance systems
- employee verification
- security check-in systems
