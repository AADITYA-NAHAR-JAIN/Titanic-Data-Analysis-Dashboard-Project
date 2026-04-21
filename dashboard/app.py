import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# -----------------------------
# Absolute Path Fix (FINAL FIX)
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE_PATH = os.path.join(BASE_DIR, "data", "processed", "cleaned_titanic.csv")

# Debug (you can remove later)
st.write("Looking for file at:", FILE_PATH)

# Check if file exists
if not os.path.exists(FILE_PATH):
    st.error("❌ File not found! Run: python main.py first")
    st.stop()

# Load data
df = pd.read_csv(FILE_PATH)

# -----------------------------
# Dashboard UI
# -----------------------------
st.title("🚢 Titanic Data Dashboard")

if st.checkbox("Show Dataset"):
    st.write(df)

# Survival Count
st.subheader("Survival Count")
fig, ax = plt.subplots()
sns.countplot(x='Survived', data=df, ax=ax)
st.pyplot(fig)

# Survival by Gender
st.subheader("Survival by Gender")
fig, ax = plt.subplots()
sns.countplot(x='Sex', hue='Survived', data=df, ax=ax)
st.pyplot(fig)

# Age Distribution
st.subheader("Age Distribution")
fig, ax = plt.subplots()
sns.histplot(df['Age'], bins=30, ax=ax)
st.pyplot(fig)