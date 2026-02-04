from transformers import pipeline

classifier = pipeline(
    "text-classification",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

FRAUD_KEYWORDS = [
    "otp", "bank", "verify", "account",
    "press", "urgent", "blocked", "kyc"
]

def detect_fraud(text: str):
    score = 0.0
    text_lower = text.lower()

    for word in FRAUD_KEYWORDS:
        if word in text_lower:
            score += 0.15

    ai_result = classifier(text)[0]
    if ai_result["label"] == "NEGATIVE":
        score += 0.2

    score = min(score, 1.0)

    label = "NORMAL"
    if score > 0.6:
        label = "FRAUD"
    elif score > 0.4:
        label = "SUSPICIOUS"

    return {
        "text": text,
        "risk_score": round(score, 2),
        "label": label
    }
