import streamlit as st
from money_mentor.crew import MoneyMentor
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="AI Money Mentor", layout="centered")

st.title("AI Money Mentor")
st.subheader("Your Personal Finance Advisor")

# -----------------------------
# USER INPUT
# -----------------------------
income = st.text_input("Monthly Income (₹)")
expenses = st.text_input("Monthly Expenses (₹)")
age = st.text_input("Age")
risk = st.selectbox("Risk Appetite", ["low", "medium", "high"])
goal = st.text_input("Financial Goal (e.g. buy house, retirement)")

# -----------------------------
# BUTTON
# -----------------------------
if st.button("Generate Financial Plan"):

    with st.spinner("Analyzing your finances..."):

        inputs = {
            "income": income,
            "expenses": expenses,
            "age": age,
            "risk_appetite": risk,
            "financial_goal": goal
        }

        try:
            result = MoneyMentor().crew().kickoff(inputs=inputs)

            st.success("Plan Generated Successfully!")

            st.markdown("### Financial Report")
            st.markdown("## AI MONEY MENTOR REPORT")
            st.markdown(result)

        except Exception as e:
            st.error(f"Error: {e}")