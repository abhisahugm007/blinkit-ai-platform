import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from database import get_engine


def dashboard():

    st.set_page_config(layout="wide")
    st.title("📊 Blinkit Analytics Dashboard")

    # ================= LOAD DATA ONCE =================
    @st.cache_data(ttl=600)
    def load_data():
        engine = get_engine()
        df = pd.read_sql("SELECT * FROM master_view", engine)

        # Ensure proper datetime
        df["date"] = pd.to_datetime(df["date"])

        return df

    df = load_data()

    # ================= GET DATE RANGE =================
    min_date = df["date"].min()
    max_date = df["date"].max()

    # ================= SIDEBAR =================
    st.sidebar.header("Filters")

    preset = st.sidebar.radio(
        "Select Time Range",
        ["Last 7 Days", "Last 30 Days", "Last 90 Days", "Full Data", "custom_range "],
    )

    # ================= FILTER LOGIC =================
    end_date = max_date
    if preset == "Last 7 Days":
        start_date = max_date - pd.Timedelta(days=7)

    elif preset == "Last 30 Days":
        start_date = max_date - pd.Timedelta(days=30)

    elif preset == "Last 90 Days":
        start_date = max_date - pd.Timedelta(days=90)

    elif preset == "Full Data":
        start_date = min_date
    else:
        start_date = st.sidebar.date_input(
            "Start Date", min_value=min_date, max_value=max_date
        )
        end_date = st.sidebar.date_input(
            "End Date", min_value=min_date, max_value=max_date
        )

        if start_date > end_date:
            st.sidebar.error("Start date must be before end date")
            start_date = min_date

    # Convert to datetime (important)
    start_date = pd.to_datetime(start_date)
    end_date = pd.to_datetime(end_date)

    # ================= FILTER =================
    filtered_df = df[(df["date"] >= start_date) & (df["date"] <= end_date)].copy()

    # ================= HANDLE MISSING DATES =================
    full_dates = pd.date_range(start=start_date, end=end_date)

    full_df = pd.DataFrame({"date": full_dates})

    filtered_df = full_df.merge(filtered_df, on="date", how="left")

    filtered_df.fillna(
        {
            "revenue": 0,
            "spend": 0,
            "roas": 0,
            "total_orders": 0,
            "avg_delay": 0,
            "late_orders": 0,
        },
        inplace=True,
    )

    # ================= UI INFO =================
    st.sidebar.write("Range:", start_date.date(), "to", end_date.date())
    st.caption(f"Showing data from {start_date.date()} to {end_date.date()}")

    # ================= KPI =================
    st.subheader("📊 Business KPIs")

    total_revenue = filtered_df["revenue"].sum()
    total_spend = filtered_df["spend"].sum()
    avg_roas = filtered_df["roas"].mean()
    avg_delay = filtered_df["avg_delay"].mean()

    # Format nicely
    def format_currency(x):
        if x >= 100000:
            return f"₹{round(x/100000,2)}L"
        elif x >= 1000:
            return f"₹{round(x/1000,2)}K"
        return f"₹{round(x,2)}"

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(label="💰 Total Revenue", value=format_currency(total_revenue))

    col2.metric(label="📢 Total Spend", value=format_currency(total_spend))

    col3.metric(label="📈 Avg ROAS", value=round(avg_roas, 2))

    col4.metric(label="⏱ Avg Delay", value=f"{round(avg_delay,2)} min")

    # ================= CHART =================
    st.subheader("📊 Revenue vs Ad Spend")

    fig = go.Figure()

    fig.add_bar(
        x=filtered_df["date"],
        y=filtered_df["spend"],
        name="Ad-Spend",
        marker_color="red",
    )
    fig.add_scatter(
        x=filtered_df["date"],
        y=filtered_df["revenue"],
        name="Revenue",
        line=dict(color="green"),
    )

    st.plotly_chart(fig, width="stretch")

    # ================= ROAS =================
    st.subheader("📈 ROAS Trend")
    st.line_chart(filtered_df.set_index("date")["roas"])

    # ================= DELIVERY =================
    st.subheader("🚚 Delivery Insights")

    col1, col2 = st.columns(2)

    col1.metric("Late Orders", int(filtered_df["late_orders"].sum()))
    col2.metric("Avg Delay", f"{round(filtered_df['avg_delay'].mean(), 2)} min")

    # ================= ALERT =================
    st.subheader("🚨 Alerts")

    if filtered_df["roas"].mean() < 2:
        st.error("⚠️ ROAS below 2")

    if filtered_df["late_orders"].sum() > 0:
        st.warning("⚠️ Delivery delays detected")
