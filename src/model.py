from xgboost import XGBClassifier
import pickle


def train_model(df):
    X = df[["hour", "day_of_week", "is_weekend"]]
    y = df["is_late"]

    model = XGBClassifier()
    model.fit(X, y)

    pickle.dump(model, open("model.pkl", "wb"))


def load_model():
    return pickle.load(open("model.pkl", "rb"))
