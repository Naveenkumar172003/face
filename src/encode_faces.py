import face_recognition
import os
import pickle
from utils import ensure_dirs
import warnings
from PIL import Image
import numpy as np


# Suppress pkg_resources warning
warnings.filterwarnings("ignore", category=UserWarning, module="face_recognition_models")

DATASET_DIR = "dataset"
ENCODINGS_DIR = "encodings"
ENCODINGS_PATH = os.path.join(ENCODINGS_DIR, "encodings.pkl")

def encode_faces():
    # Ensure required directories exist
    ensure_dirs([DATASET_DIR, ENCODINGS_DIR])

    encodings = []
    names = []

    # Loop over each person in the dataset
    for person in os.listdir(DATASET_DIR):
        person_dir = os.path.join(DATASET_DIR, person)
        if not os.path.isdir(person_dir):
            continue

        # Loop over each image of the person
        for file in os.listdir(person_dir):
            path = os.path.join(person_dir, file)
            try:
                image = face_recognition.load_image_file(path)
                face_enc = face_recognition.face_encodings(image)

                if face_enc:  # Check if at least one face is found
                    encodings.append(face_enc[0])
                    names.append(person)
                    print(f"[INFO] Encoded {person} from {file}")
                else:
                    print(f"[WARNING] No face found in {file}")

            except Exception as e:
                print(f"[ERROR] Failed to process {file}: {e}")

    # Save encodings to a pickle file
    with open(ENCODINGS_PATH, "wb") as f:
        pickle.dump((encodings, names), f)

    print(f"[INFO] Encodings saved to {ENCODINGS_PATH}!")

if __name__ == "__main__":
    encode_faces()
