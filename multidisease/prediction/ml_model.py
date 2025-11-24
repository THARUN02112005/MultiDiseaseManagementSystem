import joblib
import numpy as np
import os
import logging

# Setup basic logging to file for easy inspection
logging.basicConfig(
    filename=os.path.join(os.path.dirname(os.path.abspath(__file__)), "model_debug.log"),
    level=logging.DEBUG,
    format="%(asctime)s %(levelname)s %(message)s"
)

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models/multi_disease_model.pkl")
SCALER_PATH = os.path.join(BASE_DIR, "models/scaler.pkl")

# Load scaler and models
scaler = joblib.load(SCALER_PATH)
models = joblib.load(MODEL_PATH)

diabetes_model = models["diabetes"]
heart_model = models["heart"]
obesity_model = models["obesity"]
hypertension_model = models["hypertension"]
cholesterol_model = models["cholesterol"]


def predict_diseases(input_list, debug=False):
    """
    input_list: list of features in the exact order the model expects.
    If debug=True, function logs raw array, scaled array, and each model's proba.
    """

    arr = np.array(input_list, dtype=float).reshape(1, -1)

    # Log raw inputs
    logging.debug("RAW INPUT ARRAY: %s", arr.tolist())

    # Scale input
    scaled = scaler.transform(arr)
    logging.debug("SCALED INPUT ARRAY: %s", scaled.tolist())

    # Predict with each model (probability for positive class)
    diabetes_pred = float(diabetes_model.predict_proba(scaled)[0][1] * 100)
    heart_pred = float(heart_model.predict_proba(scaled)[0][1] * 100)
    obesity_pred = float(obesity_model.predict_proba(scaled)[0][1] * 100)
    hyper_pred = float(hypertension_model.predict_proba(scaled)[0][1] * 100)
    chol_pred = float(cholesterol_model.predict_proba(scaled)[0][1] * 100)

    # Log model outputs
    logging.debug("MODEL PROBABILITIES: diabetes=%s, heart=%s, obesity=%s, hypertension=%s, cholesterol=%s",
                  diabetes_pred, heart_pred, obesity_pred, hyper_pred, chol_pred)

    return {
        "diabetes": round(diabetes_pred, 2),
        "heart": round(heart_pred, 2),
        "obesity": round(obesity_pred, 2),
        "hypertension": round(hyper_pred, 2),
        "cholesterol": round(chol_pred, 2),
    }
