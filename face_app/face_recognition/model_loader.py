# from insightface.app import FaceAnalysis
# print("Loading InsightFace Model Once...")

# app = FaceAnalysis(
#     name="buffalo_l"
# )

# app.prepare(
#     ctx_id=-1
# )

# print("[OK] Model Loaded Successfully")

from insightface.app import FaceAnalysis

print("Loading Model...")

app = FaceAnalysis(
    name="buffalo_l",
    providers=["CPUExecutionProvider"]
)

app.prepare(
    ctx_id=-1,
    det_size=(640,640)
)

print("Loaded Successfully")

