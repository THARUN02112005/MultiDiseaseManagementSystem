# run from project root: python manage.py shell < prediction/test_predict.py
from prediction.ml_model import predict_diseases
from django.contrib.auth import get_user_model

# Build a realistic test vector (use values you used in UI)
test_input = [
    30,    # age
    170,   # height (cm)
    65,    # weight (kg)
    22.49, # bmi (computed) -- ensure same order used in training
    3,     # activity -> depends on your convert_value mapping
    2,     # sleep
    2,     # water
    1,     # stress
    0,     # smoke
    0,     # alcohol
    2000,  # calories
    20,    # sugar
    1,     # diet (numeric)
    0,     # junk
    120,   # bp_sys placeholder
    80     # bp_dia placeholder
]

print("TEST INPUT:", test_input)
print("PREDICTION:", predict_diseases(test_input, debug=True))
