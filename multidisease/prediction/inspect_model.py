import os, joblib, pprint

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "models", "multi_disease_model.pkl")
SCALER_PATH = os.path.join(BASE_DIR, "models", "scaler.pkl")

print("\n==================== LOADING MODEL & SCALER ====================\n")

# Load scaler
try:
    scaler = joblib.load(SCALER_PATH)
    print("Scaler loaded:", type(scaler))
except Exception as e:
    print("Scaler load error:", e)
    scaler = None

# Load models dict
try:
    models = joblib.load(MODEL_PATH)
    print("Models loaded:", type(models))
except Exception as e:
    print("Model load error:", e)
    models = None


print("\n==================== SCALER FEATURE INFO ====================\n")

if scaler is not None:

    if hasattr(scaler, "feature_names_in_"):
        print("FEATURE NAMES (from scaler):")
        pprint.pprint(list(scaler.feature_names_in_))

    elif hasattr(scaler, "get_feature_names_out"):
        print("FEATURE NAMES (from get_feature_names_out()):")
        pprint.pprint(list(scaler.get_feature_names_out()))

    else:
        print("⚠️ No feature name attributes found.")
        if hasattr(scaler, "n_features_in_"):
            print("Scaler expects", scaler.n_features_in_, "features.")
        if hasattr(scaler, "mean_"):
            print("Scaler mean length:", len(scaler.mean_))


print("\n==================== MODEL DICT CONTENTS ====================\n")

if isinstance(models, dict):
    print("Model keys:", list(models.keys()))
    for key, model in models.items():
        print("\nModel:", key)
        if hasattr(model, "feature_names_in_"):
            print(" -> feature_names_in_ (first 20):")
            pprint.pprint(model.feature_names_in_[:20])
        if hasattr(model, "n_features_in_"):
            print(" -> n_features_in_:", model.n_features_in_)
else:
    print("models is not a dict.")

print("\n==================== DONE ====================\n")
