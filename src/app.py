from dashboard import dashboard
from database import get_engine
from ml.predict import predict_delay
from rag.rag_pipeline import ask_question
import streamlit as st
import plotly.graph_objects as go
import os
import pandas as pd

from data_loader import load_data
from roas import calculate_roas
from kpi import calculate_kpis
from alerts import generate_alerts
from feature_engineering import create_features
from model import train_model, load_model

# from rag import build_db, query

st.set_page_config(layout="wide")
st.title("🚀 Blinkit AI Decision Platform")

orders, marketing, feedback = load_data()
df = calculate_roas(orders, marketing)

menu = st.sidebar.radio("Navigation", ["Dashboard", "Prediction", "AI Chat"])

# ================= DASHBOARD =================
# if menu == "Dashboard":
#     kpis = calculate_kpis(df)

#     col1, col2, col3 = st.columns(3)
#     col1.metric("Revenue", kpis["Revenue"])
#     col2.metric("Spend", kpis["Spend"])
#     col3.metric("ROAS", kpis["ROAS"])

#     fig = go.Figure()
#     fig.add_bar(x=df["date"], y=df["spend"], name="Spend")
#     fig.add_scatter(x=df["date"], y=df["order_total"], name="Revenue")

#     st.plotly_chart(fig)

#     alerts = generate_alerts(df)
#     for a in alerts:
#         st.warning(a)
if menu == "Dashboard":
    dashboard()

# ================= PREDICTION =================
elif menu == "Prediction":
    st.title("🚚 Delivery Delay Risk Calculator")

    # Load areas dynamically from DB
    engine = get_engine()
    areas = pd.read_sql("SELECT DISTINCT area FROM blinkit_customers", engine)
    area_list = areas["area"].dropna().tolist()

    # Inputs
    hour = st.slider("Select Hour", 0, 23, 18)

    day_map = {
        "Monday": 0,
        "Tuesday": 1,
        "Wednesday": 2,
        "Thursday": 3,
        "Friday": 4,
        "Saturday": 5,
        "Sunday": 6,
    }

    day_name = st.selectbox("Day of Week", list(day_map.keys()))
    day_of_week = day_map[day_name]

    is_weekend = 1 if day_of_week in [5, 6] else 0

    area = st.selectbox("Select Area", area_list)

    # Prediction
    if st.button("Predict Risk"):

        prob = predict_delay(hour, day_of_week, is_weekend, area)

        if prob > 0.20:
            st.error(f"💀 High Risk ({round(prob*100,2)}%)")
        elif prob > 0.10:
            st.warning(f"⚠️ Medium Risk ({round(prob*100,2)}%)")
        else:
            st.success(f"✅ Low Risk ({round(prob*100,2)}%)")

# ================= AI CHAT =================
elif menu == "AI Chat":
    st.title("🤖 AI Business Assistant")

    st.write("Ask anything about business performance, delays, or customer issues")

    query = st.text_input("Ask your question")

    if query:
        with st.spinner("Analyzing data..."):
            answer = ask_question(query)

        st.write(answer)
