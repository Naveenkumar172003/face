from PIL import Image
import numpy as np
import face_recognition

# Example: open an image and convert to RGB
path = r"C:\Users\Naveen SNK\Desktop\smart-attendance-system\dataset\person1\image1.jpg"
image = Image.open(path).convert("RGB")  # ensures 8-bit RGB
image_np = np.array(image)

# Get face encodings
face_enc = face_recognition.face_encodings(image_np)
print(face_enc)
