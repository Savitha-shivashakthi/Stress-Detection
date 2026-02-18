# train_model_demo.py
import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report
import joblib
from imblearn.over_sampling import RandomOverSampler

# === 1. Paths ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "stress_data.csv")

# === 2. Load dataset ===
data = pd.read_csv(CSV_PATH, sep="\t")
data.columns = data.columns.str.strip()  # Clean column names

# === 3. Map labels ===
label_mapping = {'Low': 0, 'Moderate': 1, 'High': 2}
data['stress_level_num'] = data['stress_level'].map(label_mapping)

# === 4. Features & Target ===
feature_names = [
    "Do you feel nervous?", "Do you have trouble relaxing?", "Do you feel stressed at work/school?",
    "Do you feel overwhelmed by responsibilities?", "Do you experience mood swings?", "Do you have trouble sleeping?",
    "Do you feel fatigued often?", "Do you get irritated easily?", "Do you find it hard to concentrate?",
    "Do you feel a lack of motivation?"
]
X = data.iloc[:, :-2]
X.columns = feature_names
y = data['stress_level_num']

# === 5. Balance dataset ===
ros = RandomOverSampler(random_state=42)
X_res, y_res = ros.fit_resample(X, y)

# === 6. Scale features ===
scaler = StandardScaler()
X_res_scaled = scaler.fit_transform(X_res)

# === 7. Train/test split ===
X_train, X_test, y_train, y_test = train_test_split(
    X_res_scaled, y_res, test_size=0.3, random_state=42, stratify=y_res
)

# === 8. Train RandomForest ===
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# === 9. Evaluation ===
y_pred = model.predict(X_test)
print("📈 Model Evaluation:")
print(classification_report(y_test, y_pred, target_names=['Low', 'Moderate', 'High']))

# === 10. Save artifacts ===
joblib.dump(model, os.path.join(BASE_DIR, "stress_model.pkl"))
joblib.dump(scaler, os.path.join(BASE_DIR, "scaler.pkl"))
joblib.dump(feature_names, os.path.join(BASE_DIR, "feature_names.pkl"))
joblib.dump(label_mapping, os.path.join(BASE_DIR, "label_mapping.pkl"))

print("✅ Model, scaler, features, and label mapping saved successfully.")


# === 11. Test predictions ===
def predict_and_show(sample, label=""):
    if any(x < 1 or x > 5 for x in sample):
        print(f"\n⚠️ Invalid input for {label}: {sample}. Values must be between 1 and 5.")
        return

    sample_df = pd.DataFrame([sample], columns=feature_names)
    sample_scaled = scaler.transform(sample_df)
    pred_class = model.predict(sample_scaled)[0]
    pred_proba = model.predict_proba(sample_scaled)[0]

    inv_label = {v: k for k, v in label_mapping.items()}
    print(f"\n🔍 Test Sample ({label}):")
    for q, ans in zip(feature_names, sample):
        print(f"   {q} → {ans}")
    print("➡️ Predicted class:", inv_label[pred_class])
    print("📊 Class probabilities:", {inv_label[i]: np.round(p, 3) for i, p in enumerate(pred_proba)})

# Example test cases
predict_and_show([1, 1, 2, 2, 2, 2, 2, 1, 1, 1], "Low")
predict_and_show([4, 4, 3, 3, 4, 3, 3, 4, 4, 3], "Moderate")
predict_and_show([5, 5, 4, 5, 5, 4, 5, 5, 4, 5], "High")
predict_and_show([5, 5, 5, 5, 5, 5, 5, 5, 5, 5], "High Extreme")
