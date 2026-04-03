import pandas as pd
from database import get_engine


def load_master_data():
    engine = get_engine()

    query = "SELECT * FROM master_view"

    df = pd.read_sql(query, engine)
    return df


def load_data():
    orders = pd.read_csv("data/blinkit_orders.csv")
    marketing = pd.read_csv("data/blinkit_marketing_performance.csv")
    feedback = pd.read_csv("data/blinkit_customer_feedback.csv")

    return orders, marketing, feedback
