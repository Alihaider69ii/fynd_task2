import streamlit as st
import pandas as pd

DATA_PATH = "data/reviews.csv"

st.title("🔐 Admin Dashboard")
st.write("Live list of all reviews:")

df = pd.read_csv(DATA_PATH)
st.dataframe(df)

st.subheader("📊 Analytics")

col1, col2 = st.columns(2)

with col1:
    st.metric("Average Rating", round(df["rating"].mean(), 2))

with col2:
    st.metric("Total Reviews", len(df))

st.bar_chart(df["rating"])
