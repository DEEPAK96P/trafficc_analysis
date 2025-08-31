import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load traffic dataset
df = pd.read_csv("synthetic_traffic.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"])
df["hour"] = df["timestamp"].dt.hour

st.title("🚦 Real-Time Traffic Congestion Dashboard")

# Show raw data
if st.checkbox("Show raw data"):
    st.write(df.head())

# Traffic per hour
hourly = df.groupby("hour")["vehicle_count"].mean().reset_index()
st.bar_chart(hourly.set_index("hour"))

# Heatmap
heatmap_df = df.groupby(["intersection_id","hour"])["vehicle_count"].mean().reset_index()
heatmap_matrix = heatmap_df.pivot("intersection_id", "hour", "vehicle_count")

st.write("### Heatmap of Traffic Congestion")
fig, ax = plt.subplots(figsize=(12,6))
sns.heatmap(heatmap_matrix, cmap="Reds", ax=ax)
st.pyplot(fig)
