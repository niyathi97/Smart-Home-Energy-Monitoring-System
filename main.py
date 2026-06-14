import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Smart Home Energy Dashboard",
    layout="wide"
)

st.title("🏠 Smart Home Energy Monitoring System")

file_path = "data/energy_logs.csv"

if os.path.exists(file_path):

    df = pd.read_csv(file_path)

    latest = df.iloc[-1]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "⚡ Voltage",
            f"{latest['Voltage']} V"
        )

        st.metric(
            "🔌 Current",
            f"{latest['Current']} A"
        )

    with col2:
        st.metric(
            "💡 Power",
            f"{latest['Power']} W"
        )

        st.metric(
            "🔋 Energy",
            f"{latest['Energy_kWh']} kWh"
        )

    with col3:
        st.metric(
            "💰 Cost",
            f"₹{latest['Cost']}"
        )

        st.metric(
            "🚨 Alert",
            latest['Alert']
        )

    st.subheader("⚡ Power Consumption Trend")
    st.line_chart(df["Power"])

    st.subheader("🔋 Energy Usage Trend")
    st.line_chart(df["Energy_kWh"])

    st.subheader("💰 Cost Trend")
    st.line_chart(df["Cost"])

    st.subheader("📋 Recent Logs")
    st.dataframe(df.tail(10))

else:
    st.warning(
        "No data found. Run energy_monitor.py first."
    )