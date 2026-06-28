from fastapi import FastAPI, File, UploadFile, HTTPException, Form
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import numpy as np
import cv2
import mediapipe as mp
from io import BytesIO
import base64
import uvicorn
from pydantic import BaseModel
from typing import Optional, List, Dict
import os
import sys

# Add the parent directory to the path for direct execution
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

try:
    from utils.landmark_extraction import extract_landmarks, normalize_landmarks
    from models.q_to_u_classifier import ASLQtoUClassifier
except ImportError:
    from asl_recognition.utils.landmark_extraction import extract_landmarks, normalize_landmarks
    from asl_recognition.models.q_to_u_classifier import ASLQtoUClassifier

app = FastAPI(
    title="ASL Q-U Recognition API",
    description="API for recognizing American Sign Language signs Q through U from images",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=True,
    max_num_hands=1,
    min_detection_confidence=0.5
)

classifier = ASLQtoUClassifier()
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'data/asl_q_to_u_model.pkl')

@app.on_event("startup")
async def startup_event():
    try:
        classifier.load(MODEL_PATH)
        print(f"Model loaded successfully from {MODEL_PATH}")
    except Exception as e:
        print(f"Error loading model: {e}")

class PredictionResponse(BaseModel):
    sign: str
    confidence: float
    landmarks: List[Dict[str, float]]
    has_hand: bool
    is_q_to_u: bool

class HealthResponse(BaseModel):
    status: str
    model_loaded: bool

@app.get("/health", response_model=HealthResponse)
async def health_check():
    model_loaded = hasattr(classifier, 'model') and classifier.model is not None
    return {
        "status": "healthy",
        "model_loaded": model_loaded
    }

@app.post("/predict", response_model=PredictionResponse)
async def predict_sign(file: UploadFile = File(...)):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")
    try:
        contents = await file.read()
        nparr = np.frombuffer(contents, np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        if image is None:
            raise HTTPException(status_code=400, detail="Invalid image format")
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = hands.process(image_rgb)
        if not results.multi_hand_landmarks:
            return {
                "sign": "no_hand",
                "confidence": 0.0,
                "landmarks": [],
                "has_hand": False,
                "is_q_to_u": False
            }
        landmarks_array = np.zeros((21, 3))
        for i, landmark in enumerate(results.multi_hand_landmarks[0].landmark):
            landmarks_array[i] = [landmark.x, landmark.y, landmark.z]
        normalized_landmarks = normalize_landmarks(landmarks_array)
        try:
            if not hasattr(classifier, 'model') or classifier.model is None:
                print("ERROR: Model is not loaded properly")
                return {
                    "sign": "error",
                    "confidence": 0.0,
                    "landmarks": [],
                    "has_hand": True,
                    "is_q_to_u": False
                }
            print(f"Making prediction with normalized landmarks shape: {normalized_landmarks.shape}")
            label, confidence = classifier.predict(normalized_landmarks)
            if label.isdigit():
                num_label = int(label)
                if 0 <= num_label <= 4:
                    letter_map = {0: 'Q', 1: 'R', 2: 'S', 3: 'T', 4: 'U'}
                    label = letter_map[num_label]
                    print(f"Mapped numeric label {num_label} to letter {label}")
            is_q_to_u = label.upper() in ["Q", "R", "S", "T", "U"]
            print(f"Is Q-U sign: {is_q_to_u}")
        except Exception as e:
            print(f"Prediction error: {str(e)}")
            import traceback
            traceback.print_exc()
            return {
                "sign": "error",
                "confidence": 0.0,
                "landmarks": [],
                "has_hand": True,
                "is_q_to_u": False
            }
        landmarks_list = []
        for i, landmark in enumerate(landmarks_array):
            landmarks_list.append({
                "x": float(landmark[0]),
                "y": float(landmark[1]),
                "z": float(landmark[2]),
                "index": i
            })
        return {
            "sign": label,
            "confidence": float(confidence),
            "landmarks": landmarks_list,
            "has_hand": True,
            "is_q_to_u": is_q_to_u
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing image: {str(e)}")

class Base64ImageRequest(BaseModel):
    image: str

@app.post("/predict/base64", response_model=PredictionResponse)
async def predict_sign_base64(request: Base64ImageRequest):
    try:
        image_data = base64.b64decode(request.image)
        nparr = np.frombuffer(image_data, np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        if image is None:
            raise HTTPException(status_code=400, detail="Invalid image format")
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = hands.process(image_rgb)
        if not results.multi_hand_landmarks:
            return {
                "sign": "no_hand",
                "confidence": 0.0,
                "landmarks": [],
                "has_hand": False,
                "is_q_to_u": False
            }
        landmarks_array = np.zeros((21, 3))
        for i, landmark in enumerate(results.multi_hand_landmarks[0].landmark):
            landmarks_array[i] = [landmark.x, landmark.y, landmark.z]
        normalized_landmarks = normalize_landmarks(landmarks_array)
        try:
            if not hasattr(classifier, 'model') or classifier.model is None:
                print("ERROR: Model is not loaded properly")
                return {
                    "sign": "error",
                    "confidence": 0.0,
                    "landmarks": [],
                    "has_hand": True,
                    "is_q_to_u": False
                }
            print(f"Making prediction with normalized landmarks shape: {normalized_landmarks.shape}")
            label, confidence = classifier.predict(normalized_landmarks)
            if label.isdigit():
                num_label = int(label)
                if 0 <= num_label <= 4:
                    letter_map = {0: 'Q', 1: 'R', 2: 'S', 3: 'T', 4: 'U'}
                    label = letter_map[num_label]
                    print(f"Mapped numeric label {num_label} to letter {label}")
            is_q_to_u = label.upper() in ["Q", "R", "S", "T", "U"]
            print(f"Is Q-U sign: {is_q_to_u}")
        except Exception as e:
            print(f"Prediction error: {str(e)}")
            import traceback
            traceback.print_exc()
            return {
                "sign": "error",
                "confidence": 0.0,
                "landmarks": [],
                "has_hand": True,
                "is_q_to_u": False
            }
        landmarks_list = []
        for i, landmark in enumerate(landmarks_array):
            landmarks_list.append({
                "x": float(landmark[0]),
                "y": float(landmark[1]),
                "z": float(landmark[2]),
                "index": i
            })
        return {
            "sign": label,
            "confidence": float(confidence),
            "landmarks": landmarks_list,
            "has_hand": True,
            "is_q_to_u": is_q_to_u
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing image: {str(e)}")

if __name__ == "__main__":
    import os
    import sys
    parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if parent_dir not in sys.path:
        sys.path.append(parent_dir)
        print(f"Added {parent_dir} to Python path")
    print(f"Starting Q-to-U API server on http://0.0.0.0:8004")
    uvicorn.run(app, host="0.0.0.0", port=8004) 