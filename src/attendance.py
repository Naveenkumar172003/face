import cv2
import pickle
import face_recognition
from ultralytics import YOLO
from utils import mark_attendance

MODEL_PATH = "models/yolov8n-face.pt"
ENCODINGS_PATH = "encodings/encodings.pkl"

def start_attendance():
    model = YOLO(MODEL_PATH)

    with open(ENCODINGS_PATH, "rb") as f:
        known_encodings, known_names = pickle.load(f)

    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame)
        for r in results:
            boxes = r.boxes.xyxy.cpu().numpy()
            for (x1, y1, x2, y2) in boxes:
                face = frame[int(y1):int(y2), int(x1):int(x2)]
                rgb_face = cv2.cvtColor(face, cv2.COLOR_BGR2RGB)
                enc = face_recognition.face_encodings(rgb_face)

                if enc:
                    matches = face_recognition.compare_faces(known_encodings, enc[0])
                    if True in matches:
                        idx = matches.index(True)
                        name = known_names[idx]
                        cv2.putText(frame, name, (int(x1), int(y1)-10),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,255,0), 2)
                        cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0,255,0), 2)
                        mark_attendance(name)

        cv2.imshow("Attendance System", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()
