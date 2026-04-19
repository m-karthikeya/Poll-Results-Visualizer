#dashboard
import streamlit as st
import pandas as pd

df = pd.read_csv("data/poll_data.csv")

st.title("Poll Results Visualizer")

st.header("Overall Distribution")
st.bar_chart(df["Option_Selected"].value_counts())

st.header("Region-wise Analysis")
region = st.selectbox("Select Region", df["Region"].unique())
filtered = df[df["Region"] == region]
st.write(filtered["Option_Selected"].value_counts())

st.header("Age Group Analysis")
age = st.selectbox("Select Age Group", df["Age_Group"].unique())
filtered_age = df[df["Age_Group"] == age]
st.write(filtered_age["Option_Selected"].value_counts())