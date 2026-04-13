import joblib
import pandas as pd


def predict_machine_status(sample_data):
    model = joblib.load("models/predictive_model.pkl")

    prediction = model.predict(sample_data)
    probability = model.predict_proba(sample_data)[0][1]

    if prediction[0] == 0:
        print(f"✅ Machine Healthy | Failure Probability: {probability:.2%}")
    else:
        print(f"🚨 Failure Predicted | Failure Probability: {probability:.2%}")