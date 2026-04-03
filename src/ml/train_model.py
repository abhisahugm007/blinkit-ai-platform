import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import LabelEncoder
from xgboost import XGBClassifier
from src.database import get_engine
from src.ml.feature_engineering import create_features


def train():
    engine = get_engine()

    # 🔥 JOIN ORDERS + CUSTOMERS
    query = """
    SELECT o.*, c.area
    FROM blinkit_orders o
    LEFT JOIN blinkit_customers c
    ON o.customer_id = c.customer_id
    """

    df = pd.read_sql(query, engine)

    # Feature engineering
    df = create_features(df)

    # Handle missing area
    df["area"] = df["area"].fillna("Unknown")

    # Encode area
    le = LabelEncoder()
    df["area_encoded"] = le.fit_transform(df["area"])

    # Features
    X = df[["hour", "day_of_week", "is_weekend", "area_encoded"]]
    y = df["is_late"]

    # Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

    # Model
    model = XGBClassifier()
    model.fit(X_train, y_train)

    # Evaluate
    preds = model.predict_proba(X_test)[:, 1]
    auc = roc_auc_score(y_test, preds)

    print(f"🔥 Model AUC: {auc}")

    # Save model + encoder
    with open("model.pkl", "wb") as f:
        pickle.dump((model, le), f)

    print("✅ Model saved successfully")


if __name__ == "__main__":
    train()
