def fuse_predictions(image_result, symptom_result):
    """
    Combine predictions from image model and symptom model
    """

    image_score = image_result.get("pneumonia", 0)
    symptom_score = symptom_result.get("infection", 0)

    final_score = (0.6 * image_score) + (0.4 * symptom_score)

    return final_score


def detect_risk(score):
    """
    Determine urgency level
    """

    if score >= 0.75:
        return "HIGH"
    elif score >= 0.5:
        return "MEDIUM"
    else:
        return "LOW"


def generate_reason(image_result, symptom_result):
    """
    Explain why prediction was made
    """

    reasons = []

    if image_result.get("pneumonia", 0) > 0.7:
        reasons.append("Abnormal lung pattern detected in X-ray")

    if symptom_result.get("infection", 0) > 0.6:
        reasons.append("Symptoms indicate respiratory infection")

    return reasons


def diagnose_patient(image_result, symptom_result):
    """
    Full diagnosis pipeline
    """

    score = fuse_predictions(image_result, symptom_result)

    risk = detect_risk(score)

    reasons = generate_reason(image_result, symptom_result)

    return {
    "primary_diagnosis": "pneumonia",
    "confidence": round(score,2),
    "risk_level": risk,
    "reasons": reasons,
    "possible_conditions": {
        "pneumonia": round(score,2),
        "bronchitis": 0.12,
        "tuberculosis": 0.05
    }
}