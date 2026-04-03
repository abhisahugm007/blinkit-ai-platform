import pandas as pd


def create_features(df):
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["promised_delivery_time"] = pd.to_datetime(df["promised_delivery_time"])
    df["actual_delivery_time"] = pd.to_datetime(df["actual_delivery_time"])

    # Time features
    df["hour"] = df["order_date"].dt.hour
    df["day_of_week"] = df["order_date"].dt.dayofweek
    df["is_weekend"] = df["day_of_week"].isin([5, 6]).astype(int)

    # REAL delay calculation
    df["delay_minutes"] = (
        df["actual_delivery_time"] - df["promised_delivery_time"]
    ).dt.total_seconds() / 60

    # Target variable
    df["is_late"] = (df["delay_minutes"] > 5).astype(int)

    return df
