def generate_alerts(df):
    alerts = []

    if df["roas"].mean() < 2:
        alerts.append("⚠️ ROAS below 2. Campaign not profitable")

    if df["order_total"].sum() < df["spend"].sum():
        alerts.append("⚠️ Loss detected")

    return alerts
