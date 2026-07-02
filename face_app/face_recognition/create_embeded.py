import cv2
import numpy as np
from numpy.linalg import norm
from PIL import Image

from .model_loader import app

class FaceRecognitionSystem:

    def __init__(self):
        self.app = app

    def read_image(self, image_file):
        image = Image.open(image_file).convert("RGB")
        image = np.array(image)
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
        return image

    def get_face(self, image):
        faces = self.app.get(image)

        if len(faces) == 0:
            return None

        return faces[0]

    def cosine_similarity(self, emb1, emb2):
        return np.dot(emb1, emb2) / (norm(emb1) * norm(emb2))

    def compare_faces(self, image1, image2, threshold=0.5):

        img1 = self.read_image(image1)
        img2 = self.read_image(image2)

        face1 = self.get_face(img1)
        face2 = self.get_face(img2)

        if face1 is None:
            return {
                "success": False,
                "message": "No face detected in image1"
            }

        if face2 is None:
            return {
                "success": False,
                "message": "No face detected in image2"
            }

        emb1 = face1.embedding
        emb2 = face2.embedding

        similarity = float(self.cosine_similarity(emb1, emb2))

        return {
            "success": True,
            "matched": similarity >= threshold,
            "similarity": similarity,
            "threshold": threshold
        }