# import cv2
# import numpy as np
# from numpy.linalg import norm
# import os
# from insightface.app import FaceAnalysis
# # from liveness.liveness import liveness_check

# class FaceRecognitionSystem:
#     def __init__(self):
#         print("Loading InsightFace model...")

#         # Load model (downloads automatically first time)
#         self.app = FaceAnalysis(name='buffalo_l')
        
#         self.app.prepare(ctx_id=-1)  # CPU

#         print("✓ Model loaded successfully!")

#     def load_image(self, path):

        
#         if not os.path.exists(path):
#             raise FileNotFoundError(path)
#         return cv2.imread(path)

#     def get_face(self, image):
#         faces = self.app.get(image)
#         if len(faces) == 0:
#             return None
#         return faces[0]

#     def cosine_similarity(self, a, b):
#         return np.dot(a, b) / (norm(a) * norm(b))

#     def compare_faces(self, img1_path, img2_path, threshold=0.5):
#         print("\n=== FACE COMPARISON (INSIGHTFACE) ===")

#         img1 = self.load_image(img1_path)
        
#         img2 = self.load_image(img2_path)

#         face1 = self.get_face(img1)
#         face2 = self.get_face(img2)

#         if face1 is None or face2 is None:
#             print("❌ Face not detected")
#             return

#         emb1 = face1.embedding
#         emb2 = face2.embedding

#         similarity = self.cosine_similarity(emb1, emb2)

#         print(f"Similarity: {similarity:.4f}")

#         if similarity > threshold:
#             print("✅ SAME PERSON")
#         else:
#             print("❌ DIFFERENT PERSON")

#         self.save_results(img1, img2, face1, face2)

#     def save_results(self, img1, img2, face1, face2):
#         os.makedirs("results", exist_ok=True)

#         for img, face, name in [(img1, face1, "face1"), (img2, face2, "face2")]:
#             box = face.bbox.astype(int)
#             x1, y1, x2, y2 = box

#             cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
#             cv2.imwrite(f"results/{name}_detected.jpg", img)

#         print("✓ Results saved in /results folder")
#     # def test_compare(self):

#     #     self.compare_faces(
#     #         "images/face1_test1.jpg",
#     #         "images/face2_test_old.jpg"
#     #     )


# if __name__ == "__main__":
#     system = FaceRecognitionSystem()
#     system.compare_faces(
#     "images/1.jpg",
#     "images/2.jpg"
# )
import cv2
import numpy as np
from numpy.linalg import norm
import os
from insightface.app import FaceAnalysis
# from liveness.liveness import liveness_check

class FaceRecognitionSystem:
    def __init__(self):
        print("Loading InsightFace model...")

        # Load model (downloads automatically first time)
        self.app = FaceAnalysis(name='buffalo_l')
        
        self.app.prepare(ctx_id=-1)  # CPU

        print("[OK] Model loaded successfully!")

    def load_image(self, path):

        
        if not os.path.exists(path):
            raise FileNotFoundError(path)
        return cv2.imread(path)

    def get_face(self, image):
        faces = self.app.get(image)
        if len(faces) == 0:
            return None
        return faces[0]

    def cosine_similarity(self, a, b):
        return np.dot(a, b) / (norm(a) * norm(b))

    def compare_faces(self, img1_path, img2_path, threshold=0.5):
        print("\n=== FACE COMPARISON (INSIGHTFACE) ===")

        img1 = self.load_image(img1_path)
        img2 = self.load_image(img2_path)

        face1 = self.get_face(img1)
        face2 = self.get_face(img2)

        if face1 is None or face2 is None:
            print("❌ Face not detected")
            return

        emb1 = face1.embedding
        emb2 = face2.embedding

        similarity = self.cosine_similarity(emb1, emb2)

        print(f"Similarity: {similarity:.4f}")

        if similarity > threshold:
            print("✅ SAME PERSON")
        else:
            print("❌ DIFFERENT PERSON")

        self.save_results(img1, img2, face1, face2)

    def save_results(self, img1, img2, face1, face2):
        os.makedirs("results", exist_ok=True)

        for img, face, name in [(img1, face1, "face1"), (img2, face2, "face2")]:
            box = face.bbox.astype(int)
            x1, y1, x2, y2 = box

            cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.imwrite(f"results/{name}_detected.jpg", img)

        print("[OK] Results saved in /results folder")


# if __name__ == "__main__":
#     system = FaceRecognitionSystem()
#     system.compare_faces("E:/attendance/attendance/images/1.jpg", "E:/attendance/attendance/images/2.jpg")
#     # print("Running Liveness Check...")

#     # is_live, live_img = liveness_check()

#     # if is_live:
#     #     print("Liveness Passed → Running Face Match")
#     #     system.compare_faces("face1_test.jpg", live_img)
#     # else:
#     #     print("❌ Spoof detected. Access denied.")