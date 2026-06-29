from fastapi import FastAPI, UploadFile, File
from PIL import Image
import io

from detector import detect_objects

app = FastAPI(title="Driver Camera API")


@app.get("/")
def home():
    return {
        "status": "running"
    }


@app.post("/detect")
async def detect(file: UploadFile = File(...)):
    image_bytes = await file.read()

    image = Image.open(io.BytesIO(image_bytes))

    detections = detect_objects(image)

    return {
        "detections": detections
    }