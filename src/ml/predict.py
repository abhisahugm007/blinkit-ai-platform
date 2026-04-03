import pickle
import pandas as pd


def load_model():
    return pickle.load(open("model.pkl", "rb"))


def predict_delay(hour, day_of_week, is_weekend, area):
    model, le = load_model()

    # Handle unknown area
    if area not in le.classes_:
        area = "Unknown"

    area_encoded = le.transform([area])[0]

    input_df = pd.DataFrame(
        {
            "hour": [hour],
            "day_of_week": [day_of_week],
            "is_weekend": [is_weekend],
            "area_encoded": [area_encoded],
        }
    )

    prob = model.predict_proba(input_df)[0][1]

    return prob
