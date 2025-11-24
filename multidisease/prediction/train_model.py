import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

# Create synthetic dataset
np.random.seed(42)

data = pd.DataFrame({
    "age": np.random.randint(18, 70, 500),
    "height": np.random.randint(140, 200, 500),
    "weight": np.random.randint(40, 120, 500),
    "activity": np.random.randint(1, 5, 500),
    "sleep": np.random.randint(4, 10, 500),
    "water": np.random.randint(1, 10, 500),
    "stress": np.random.randint(1, 10, 500),
    "smoke": np.random.randint(0, 2, 500),
    "alcohol": np.random.randint(0, 2, 500),
    "calories": np.random.randint(1200, 3500, 500),
    "sugar": np.random.randint(1, 30, 500),
    "diet": np.random.randint(1, 5, 500),
    "junk": np.random.randint(1, 7, 500),
    "bp_sys": np.random.randint(100, 160, 500),
    "bp_dia": np.random.randint(70, 110, 500),
    "family": np.random.randint(0, 2, 500),
})

# Synthetic disease labels (random)
data["diabetes"] = np.random.randint(0, 2, 500)
data["heart"] = np.random.randint(0, 2, 500)
data["obesity"] = np.random.randint(0, 2, 500)
data["hypertension"] = np.random.randint(0, 2, 500)
data["cholesterol"] = np.random.randint(0, 2, 500)

features = data.drop(["diabetes", "heart", "obesity", "hypertension", "cholesterol"], axis=1)
labels = data[["diabetes", "heart", "obesity", "hypertension", "cholesterol"]]

# Scale features
scaler = StandardScaler()
scaled_features = scaler.fit_transform(features)

# Train 5 different models
models = {}
for disease in labels.columns:
    clf = RandomForestClassifier()
    clf.fit(scaled_features, labels[disease])
    models[disease] = clf

# Save model and scaler
BASE = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE, "models")

if not os.path.exists(MODEL_DIR):
    os.makedirs(MODEL_DIR)

joblib.dump(models, os.path.join(MODEL_DIR, "multi_disease_model.pkl"))
joblib.dump(scaler, os.path.join(MODEL_DIR, "scaler.pkl"))

print("Model & Scaler Trained Successfully!")
