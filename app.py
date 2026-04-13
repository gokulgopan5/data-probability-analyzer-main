import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import random

# Page config
st.set_page_config(page_title="Data Analyzer", layout="wide")

# Title
st.title("📊 Data + Probability Analyzer")

# Sidebar
st.sidebar.title("Navigation")
menu = st.sidebar.radio("Go to", ["Home", "Upload & Preview", "Statistics", "Probability", "Simulation"])

# Global variable
df = None

# File upload (shared across pages)
uploaded_file = st.sidebar.file_uploader("Upload Dataset", type=["csv", "xlsx"])

if uploaded_file is not None:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

# ---------------- HOME ----------------
if menu == "Home":
    st.markdown("""
    ## 👋 Welcome
    
    This app helps you:
    - Analyze datasets 📊
    - Visualize data 📈
    - Calculate probabilities 🎯
    - Run simulations 🎲
    
    👉 Upload a dataset from the sidebar to begin!
    """)

# ---------------- UPLOAD ----------------
elif menu == "Upload & Preview":

    if df is not None:
        st.subheader("📂 Dataset Preview")

        col1, col2 = st.columns(2)

        with col1:
            st.write("### First Rows")
            st.write(df.head())

        with col2:
            st.write("### Dataset Info")
            st.write("Rows:", df.shape[0])
            st.write("Columns:", df.shape[1])
            st.write("Missing Values:")
            st.write(df.isnull().sum())

        # Missing value handling
        st.subheader("🧹 Handle Missing Values")

        option = st.selectbox("Choose method", ["None", "Drop Rows", "Fill Mean", "Fill Median"])

        if option == "Drop Rows":
            df = df.dropna()
        elif option == "Fill Mean":
            df = df.fillna(df.mean(numeric_only=True))
        elif option == "Fill Median":
            df = df.fillna(df.median(numeric_only=True))

        st.success("Preprocessing Applied ✅")

    else:
        st.warning("Please upload a dataset first!")

# ---------------- STATISTICS ----------------
elif menu == "Statistics":

    if df is not None:

        st.subheader("📊 Statistical Summary")

        st.write(df.describe())

        num_cols = df.select_dtypes(include=np.number).columns

        if len(num_cols) > 0:
            column = st.selectbox("Select column", num_cols)

            col1, col2 = st.columns(2)

            with col1:
                st.write("### Histogram")
                fig, ax = plt.subplots()
                ax.hist(df[column], bins=20)
                st.pyplot(fig)

            with col2:
                st.write("### Box Plot")
                fig2, ax2 = plt.subplots()
                sns.boxplot(x=df[column], ax=ax2)
                st.pyplot(fig2)

        cat_cols = df.select_dtypes(include='object').columns

        if len(cat_cols) > 0:
            st.subheader("📊 Categorical Analysis")

            cat_col = st.selectbox("Select category", cat_cols)

            col1, col2 = st.columns(2)

            with col1:
                st.write(df[cat_col].value_counts())

            with col2:
                st.bar_chart(df[cat_col].value_counts())

    else:
        st.warning("Upload dataset first!")

# ---------------- PROBABILITY ----------------
elif menu == "Probability":

    if df is not None:

        st.subheader("🎯 Probability Calculator")

        col1, col2 = st.columns(2)

        with col1:
            col = st.selectbox("Column 1", df.columns)
            value = st.text_input("Value 1")

        with col2:
            col2_name = st.selectbox("Column 2", df.columns)
            value2 = st.text_input("Value 2")

        if st.button("Calculate Basic Probability"):
            prob = (df[col].astype(str) == value).sum() / len(df)
            st.success(f"P(A) = {prob}")

        if st.button("Calculate AND Probability"):
            prob = ((df[col].astype(str) == value) & (df[col2_name].astype(str) == value2)).sum() / len(df)
            st.success(f"P(A AND B) = {prob}")

        if st.button("Conditional Probability"):
            numerator = ((df[col].astype(str) == value) & (df[col2_name].astype(str) == value2)).sum()
            denominator = (df[col2_name].astype(str) == value2).sum()

            if denominator != 0:
                st.success(f"P(A|B) = {numerator / denominator}")
            else:
                st.error("Division by zero!")

    else:
        st.warning("Upload dataset first!")

# ---------------- SIMULATION ----------------
elif menu == "Simulation":

    st.subheader("🎲 Simulations")

    tab1, tab2 = st.tabs(["Coin Toss", "Dice Roll"])

    with tab1:
        n = st.slider("Number of tosses", 10, 1000, 100)

        if st.button("Run Coin Simulation"):
            results = [random.choice(["H", "T"]) for _ in range(n)]
            st.write("Heads:", results.count("H"))
            st.write("Tails:", results.count("T"))

    with tab2:
        n2 = st.slider("Number of rolls", 10, 1000, 100)

        if st.button("Run Dice Simulation"):
            rolls = [random.randint(1, 6) for _ in range(n2)]
            st.write(pd.Series(rolls).value_counts())