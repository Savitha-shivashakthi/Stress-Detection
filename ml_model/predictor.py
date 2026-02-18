# core/ml_model/predictor.py
import pandas as pd
import numpy as np
import joblib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load artifacts
model = joblib.load(os.path.join(BASE_DIR, "stress_model.pkl"))
scaler = joblib.load(os.path.join(BASE_DIR, "scaler.pkl"))
features = joblib.load(os.path.join(BASE_DIR, "feature_names.pkl"))
label_mapping = joblib.load(os.path.join(BASE_DIR, "label_mapping.pkl"))
inv_label_mapping = {v: k for k, v in label_mapping.items()}

def predict_stress_level(input_list):
    """
    input_list: list of 10 answers (1–5)
    returns: dict with label, confidence, probabilities
    """
    if len(input_list) != len(features):
        raise ValueError(f"Expected {len(features)} inputs, got {len(input_list)}")

    # Wrap input in DataFrame with proper feature names
    input_df = pd.DataFrame([input_list], columns=features)

    # Scale properly
    input_scaled = scaler.transform(input_df)

    # Predict
    numeric_pred = model.predict(input_scaled)[0]
    proba = model.predict_proba(input_scaled)[0]

    # Map numeric to label
    label_pred = inv_label_mapping[numeric_pred]
    confidence = float(proba[numeric_pred])

    # Map probabilities
    prob_dict = {inv_label_mapping[i]: float(prob) for i, prob in enumerate(proba)}

    return {"label": label_pred, "confidence": confidence, "probabilities": prob_dict}
