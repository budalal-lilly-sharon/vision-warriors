from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import numpy as np
import cv2
import tempfile

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def detect_skin_tone(image_bytes):
    file_bytes = np.frombuffer(image_bytes, np.uint8)
    image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

    avg_color = np.mean(image, axis=(0,1))
    brightness = np.mean(avg_color)

    if brightness > 200:
        return "Fair"
    elif brightness > 150:
        return "Medium"
    elif brightness > 100:
        return "Olive"
    else:
        return "Deep"

@app.post("/recommend")
async def recommend(file: UploadFile = File(...), gender: str = Form(...)):

    contents = await file.read()
    skin_tone = detect_skin_tone(contents)

    recommendation = f"""
    Style Recommendation for {gender} ({skin_tone} tone):

    ✔ Try neutral & earthy colors
    ✔ Smart casual outfits
    ✔ Minimal accessories
    ✔ Balanced contrast combinations
    """

    return {
        "skin_tone": skin_tone,
        "recommendation": recommendation
    }