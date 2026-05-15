import joblib
from risk_engine import calculate_risk

def load_model():
    return joblib.load("models/phishing_model.pkl")

model = None

def predict_url(url):
    global model

    if model is None:
        model = load_model()

    ml_prob = model.predict_proba([url])[0][1]
    risk_score = calculate_risk(url, ml_prob)

    if risk_score > 70:
        return "PHISHING", risk_score
    elif risk_score > 40:
        return "SUSPICIOUS", risk_score
    else:
        return "SAFE", risk_score
    