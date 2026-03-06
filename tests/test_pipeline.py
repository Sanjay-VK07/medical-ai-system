import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from models.image_model import predict_image_disease
from models.symptom_lab_model import analyze_symptoms_lab
from core.fusion_engine import diagnose_patient

image_result = predict_image_disease()

symptom_result = analyze_symptoms_lab()

result = diagnose_patient(image_result, symptom_result)

print(result)