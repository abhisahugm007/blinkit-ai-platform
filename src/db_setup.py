import pandas as pd
from database import get_engine


def load_csv_to_db():
    engine = get_engine()

    orders = pd.read_csv("data/blinkit_orders.csv")
    marketing = pd.read_csv("data/blinkit_marketing_performance.csv")
    feedback = pd.read_csv("data/blinkit_customer_feedback.csv")
    customers = pd.read_csv("data/blinkit_customers.csv")
    orders_items = pd.read_csv("data/blinkit_order_items.csv")
    products = pd.read_csv("data/blinkit_products.csv")

    # Auto create tables
    customers.to_sql("blinkit_customers", engine, if_exists="replace", index=False)
    orders_items.to_sql("blinkit_order_items", engine, if_exists="replace", index=False)
    products.to_sql("blinkit_products", engine, if_exists="replace", index=False)
    orders.to_sql("blinkit_orders", engine, if_exists="replace", index=False)
    marketing.to_sql(
        "blinkit_marketing_performance", engine, if_exists="replace", index=False
    )
    feedback.to_sql(
        "blinkit_customer_feedback", engine, if_exists="replace", index=False
    )

    print("✅ Tables created and data loaded")


if __name__ == "__main__":
    load_csv_to_db()
