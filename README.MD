# Smart Attendance System 🎯

A Face Recognition-based Smart Attendance System using **YOLOv8 + Face Recognition**.

## 🚀 Features
- Detect faces using YOLOv8
- Recognize individuals from dataset
- Mark attendance automatically in CSV
- Optional Streamlit GUI

## 📂 Project Structure
- `dataset/` → Face images of people
- `models/` → YOLOv8 pretrained face model
- `encodings/` → Saved face encodings
- `attendance/` → Attendance logs
- `src/` → Source code
- `main.py` → Entry point

## ⚡ Usage
1. Collect face images in `dataset/Name/`.
2. Run `python src/encode_faces.py` to generate encodings.
3. Run `python main.py` to start attendance system.
