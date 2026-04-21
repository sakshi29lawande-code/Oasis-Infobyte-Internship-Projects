import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# Page Config
st.set_page_config(page_title="Advanced BMI Calculator", layout="centered")

# Title
st.title("🏋️ Advanced BMI Calculator")

# BMI Formula
st.markdown("### 📌 BMI Formula")
st.latex("BMI = \\frac{weight}{height^2}")

# Inputs
col1, col2 = st.columns(2)

with col1:
    height = st.number_input("Height (meters)", 0.5, 8.5, 1.7)
    age = st.number_input("Age", 5, 100, 21)

with col2:
    weight = st.number_input("Weight (kg)", 10.0, 200.0, 70.0)
    gender = st.selectbox("Gender", ["Male", "Female"])

# Session State
if "history" not in st.session_state:
    st.session_state.history = []

# Button
if st.button("Calculate BMI"):

    bmi = round(weight / (height ** 2), 2)
    st.success(f"✅ Your BMI is: {bmi}")

    # Category
    if bmi < 18.5:
        category = "Underweight"
        st.warning(category)
        advice = "Eat more nutritious food"
    elif bmi < 25:
        category = "Normal"
        st.success(category)
        advice = "Maintain your lifestyle"
    elif bmi < 30:
        category = "Overweight"
        st.warning(category)
        advice = "Exercise regularly"
    else:
        category = "Obese"
        st.error(category)
        advice = "Consult doctor"

    st.info(f"💡 Advice: {advice}")

    # Ideal Weight
    min_w = round(18.5 * height**2, 2)
    max_w = round(24.9 * height**2, 2)
    st.write(f"🎯 Ideal Weight: {min_w} kg - {max_w} kg")

    # BMR Calculation
    if gender == "Male":
        bmr = 10 * weight + 6.25 * (height * 100) - 5 * age + 5
    else:
        bmr = 10 * weight + 6.25 * (height * 100) - 5 * age - 161

    st.write(f"🔥 Daily Calories (BMR): {round(bmr,2)} kcal")

    # Save History
    st.session_state.history.append({
        "BMI": bmi,
        "Category": category,
        "Calories": round(bmr, 2),
        "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

# Show History
if st.session_state.history:

    st.subheader("📊 BMI History")

    df = pd.DataFrame(st.session_state.history)
    st.dataframe(df, use_container_width=True)

    # Graph
    st.subheader("📈 BMI Progress")
    fig, ax = plt.subplots()
    ax.plot(df["BMI"], marker='o')
    ax.set_xlabel("Attempts")
    ax.set_ylabel("BMI")
    ax.set_title("BMI Trend")
    st.pyplot(fig)

    # Pie Chart
    st.subheader("🥧 Category Distribution")
    fig2, ax2 = plt.subplots()
    df["Category"].value_counts().plot.pie(autopct='%1.1f%%', ax=ax2)
    ax2.set_ylabel("")
    st.pyplot(fig2)

    # Download CSV
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button("📥 Download Report", csv, "bmi_report.csv", "text/csv")

# Clear History
if st.button("🗑️ Clear History"):
    st.session_state.history = []
    st.success("History Cleared!")