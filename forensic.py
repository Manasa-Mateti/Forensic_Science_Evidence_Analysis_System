import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Forensic Science Dashboard", layout="wide")

st.title("Forensic Science Evidence Analysis System")

# File uploader
uploaded_file = st.file_uploader("Upload Forensic CSV File", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.read_csv("forensic_data.csv")

st.subheader("Raw Evidence Data")
st.dataframe(df)

# Basic Metrics
st.subheader("Case Summary")

col1, col2, col3 = st.columns(3)

col1.metric("Total Cases", len(df))
col2.metric("Open Cases", len(df[df["Status"] == "Open"]))
col3.metric("Closed Cases", len(df[df["Status"] == "Closed"]))

# High Fingerprint Match Detection
st.subheader("High Fingerprint Match Detection")

high_match = df[df["Fingerprint_Match_Score"] > 80]
st.write("Suspects with High Match (>80):")
st.dataframe(high_match)

# Alcohol Level Alert
st.subheader("Blood Alcohol Level Alert")

high_alcohol = df[df["Blood_Alcohol_Level"] > 0.10]
st.write("Alcohol Level Above Legal Limit (0.10):")
st.dataframe(high_alcohol)

# Crime Type Distribution
st.subheader("Crime Type Distribution")

crime_counts = df["Crime_Type"].value_counts()

fig = plt.figure()
plt.bar(crime_counts.index, crime_counts.values)
plt.xlabel("Crime Type")
plt.ylabel("Number of Cases")
plt.title("Crime Distribution")
st.pyplot(fig)

# Location Analysis
st.subheader("Location Based Case Count")

location_counts = df["Location"].value_counts()

fig2 = plt.figure()
plt.bar(location_counts.index, location_counts.values)
plt.xlabel("Location")
plt.ylabel("Number of Cases")
plt.title("Cases by Location")
st.pyplot(fig2)

# Automated Forensic Insight
st.subheader("Automated Investigation Insight")

if len(high_match) > 0:
    st.warning("High probability suspects detected based on fingerprint scores.")
else:
    st.success("No high fingerprint matches detected.")

if len(high_alcohol) > 0:
    st.warning("Some cases involve high blood alcohol levels.")
else:
    st.success("No abnormal alcohol levels detected.")

st.info("Forensic Report Generated Successfully.")