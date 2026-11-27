
import streamlit as st
import pandas as pd
import json
import math
from pathlib import Path

st.set_page_config(
    page_title="Time Series Analytics Engine",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Time Series Analytics Engine")
st.caption("Interactive Data Analytics and Visualization")

# Load existing project data
if "data" not in st.session_state:
    file_path = Path(__file__).with_name("output.json")

    with open(file_path, "r", encoding="utf-8-sig") as file:
        output = json.load(file)

    st.session_state.data = output[-1]["data"]

# Sidebar
st.sidebar.header("Data Management")

# Manual data insertion
st.sidebar.subheader("Insert New Data")

timestamp = st.sidebar.number_input(
    "Timestamp", min_value=0, value=1006, step=1
)

value = st.sidebar.number_input(
    "Data Value", value=50.0
)

if st.sidebar.button("Insert Data"):
    st.session_state.data.append({
        "t": int(timestamp),
        "v": float(value)
    })
    st.sidebar.success("Data inserted successfully!")

# CSV file uploading
st.sidebar.subheader("Upload CSV Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Choose a CSV file", type=["csv"]
)

if uploaded_file is not None:
    if st.sidebar.button("Load CSV Data"):
        try:
            uploaded_data = pd.read_csv(uploaded_file)

            if {"t", "v"}.issubset(uploaded_data.columns):
                records = []

                for _, row in uploaded_data.iterrows():
                    t = float(row["t"])
                    v = float(row["v"])

                    if not math.isfinite(t) or not t.is_integer():
                        raise ValueError("Invalid timestamp")

                    if not math.isfinite(v):
                        raise ValueError("Invalid data value")

                    records.append({
                        "t": int(t),
                        "v": v
                    })

                if records:
                    st.session_state.data = records
                    st.sidebar.success("CSV uploaded successfully!")
                else:
                    st.sidebar.error("CSV file is empty.")
            else:
                st.sidebar.error("CSV must contain t and v columns.")

        except Exception as e:
            st.sidebar.error(f"Invalid CSV: {e}")

# Prepare dataset
df = pd.DataFrame(st.session_state.data)
df = df.sort_values("t").reset_index(drop=True)

# Range querying
st.sidebar.subheader("Timestamp Range")

start = st.sidebar.number_input(
    "Start Timestamp",
    value=int(df["t"].min()),
    step=1
)

end = st.sidebar.number_input(
    "End Timestamp",
    value=int(df["t"].max()),
    step=1
)

filtered = df[
    (df["t"] >= start) &
    (df["t"] <= end)
]

if filtered.empty:
    st.warning("No data available in the selected range.")
    st.stop()

# Statistical calculations
count = len(filtered)
average = float(filtered["v"].mean())
minimum = float(filtered["v"].min())
maximum = float(filtered["v"].max())

# Dashboard metrics
st.subheader("Analytics Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Records", count)
col2.metric("Average Value", f"{average:.2f}")
col3.metric("Minimum Value", f"{minimum:.2f}")
col4.metric("Maximum Value", f"{maximum:.2f}")

st.divider()

# Data visualization
st.subheader("Time Series Visualization")

chart1, chart2 = st.columns(2)

with chart1:
    st.markdown("### Line Chart")
    st.line_chart(filtered, x="t", y="v")

with chart2:
    st.markdown("### Bar Chart")
    st.bar_chart(filtered, x="t", y="v")

# Display data
st.subheader("Time Series Dataset")

st.dataframe(
    filtered.rename(columns={
        "t": "Timestamp",
        "v": "Value"
    }),
    hide_index=True,
    width="stretch"
)

# JSON export
analytics = {
    "data": filtered.to_dict(orient="records"),
    "count": count,
    "average": average,
    "min": minimum,
    "max": maximum
}

json_data = json.dumps(analytics, indent=4)

st.subheader("Export Analytics Results")

st.download_button(
    label="Download JSON",
    data=json_data,
    file_name="analytics_results.json",
    mime="application/json"
)

st.download_button(
    label="Download CSV",
    data=filtered.to_csv(index=False),
    file_name="time_series_data.csv",
    mime="text/csv"
)

with st.expander("View JSON Output"):
    st.json(analytics)

st.divider()
st.caption("Time Series Analytics Engine | Python and Streamlit")
