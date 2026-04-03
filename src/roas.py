import pandas as pd


def calculate_roas(orders, marketing):
    orders["date"] = pd.to_datetime(orders["order_date"]).dt.date
    marketing["date"] = pd.to_datetime(marketing["date"]).dt.date

    revenue = orders.groupby("date")["order_total"].sum().reset_index()
    spend = marketing.groupby("date")["spend"].sum().reset_index()

    df = revenue.merge(spend, on="date", how="left")
    df["spend"] = df["spend"].fillna(0)

    df["roas"] = df.apply(
        lambda x: x["order_total"] / x["spend"] if x["spend"] > 0 else 0, axis=1
    )

    return df
