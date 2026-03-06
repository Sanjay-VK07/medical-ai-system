from fastapi import FastAPI

from models.image_model import predict_image_disease
from models.symptom_lab_model import analyze_symptoms_lab
from core.fusion_engine import diagnose_patient

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Medical AI Diagnosis System API"}


@app.get("/diagnose")
def diagnose():

    image_result = predict_image_disease()

    symptom_result = analyze_symptoms_lab()

    result = diagnose_patient(image_result, symptom_result)

    return result