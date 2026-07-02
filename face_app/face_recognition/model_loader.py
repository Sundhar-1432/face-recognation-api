from insightface.app import FaceAnalysis
print("Loading InsightFace Model Once...")

app = FaceAnalysis(
    name="buffalo_l"
)

app.prepare(
    ctx_id=-1
)

print("[OK] Model Loaded Successfully")


