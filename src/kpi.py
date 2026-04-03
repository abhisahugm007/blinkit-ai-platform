def calculate_kpis(df):
    return {
        "Revenue": round(df["order_total"].sum(), 2),
        "Spend": round(df["spend"].sum(), 2),
        "ROAS": round(df["roas"].mean(), 2),
    }
