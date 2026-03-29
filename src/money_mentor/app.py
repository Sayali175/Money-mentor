import streamlit as st
import matplotlib.pyplot as plt
from money_mentor.crew import MoneyMentor
from money_mentor.finance_engine import calculate_required_sip, advanced_health_score
from dotenv import load_dotenv

load_dotenv()

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="AI Money Mentor", layout="wide")

# -----------------------------
# HEADER
# -----------------------------
st.markdown("# 💰 AI Money Mentor")
st.markdown("### Your Smart Financial Planning Assistant")
st.markdown("---")

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("💡 Smart Tips")
st.sidebar.write("✔ Save at least 20% of your income")
st.sidebar.write("✔ Invest regularly via SIP")
st.sidebar.write("✔ Avoid unnecessary expenses")
st.sidebar.write("✔ Build emergency fund (6 months)")

# -----------------------------
# INPUT SECTION
# -----------------------------
with st.container():
    st.markdown("## 📥 Enter Your Financial Details")

    col1, col2 = st.columns(2)

    with col1:
        income = st.number_input("Monthly Income (₹)", min_value=0)
        age = st.number_input("Age", min_value=0)
        savings = st.number_input("Current Savings (₹)", min_value=0)
        risk = st.selectbox("Risk Appetite", ["low", "medium", "high"])

    with col2:
        expenses = st.number_input("Monthly Expenses (₹)", min_value=0)
        debt = st.number_input("Monthly Debt/EMI (₹)", min_value=0)
        goal = st.text_input("Financial Goal (e.g. buy house, retirement)")
        goal_amount = st.number_input("🎯 Goal Amount (₹)", min_value=0)
        years = st.slider("Years to Invest", 1, 30, 10)

    event = st.selectbox(
        "Life Event",
        [
            "None", "Marriage", "New Baby", "Bonus", "Job Change",
            "Salary Hike", "Job Loss", "Buying House",
            "Child Education", "Medical Emergency",
            "Retirement Planning", "Inheritance"
        ]
    )

st.markdown("---")

# -----------------------------
# BUTTON
# -----------------------------
if st.button("🚀 Generate Financial Plan"):

    if income == 0 or expenses == 0:
        st.error("⚠️ Please enter valid Income and Expenses")

    else:
        with st.spinner("Analyzing your finances..."):

            try:
                # -----------------------------
                # AI CREW OUTPUT
                # -----------------------------
                inputs = {
                    "income": income,
                    "expenses": expenses,
                    "age": age,
                    "risk_appetite": risk,
                    "financial_goal": goal
                }

                crew_output = MoneyMentor().crew().kickoff(inputs=inputs)
                result = crew_output.raw

                st.success("✅ Plan Generated Successfully!")

                # -----------------------------
                # HEALTH SCORE
                # -----------------------------
                score, breakdown = advanced_health_score(income, expenses, savings, debt)

                st.markdown("## 🧠 Advanced Money Health Score")

                col1, col2 = st.columns([1, 2])

                col1.metric("Score", f"{score}/100")

                with col2:
                    for key, value in breakdown.items():
                        st.write(f"✔ {key}: {value}")

                if score >= 80:
                    st.success("Excellent Financial Health 🚀")
                elif score >= 60:
                    st.warning("Good, but can improve ⚠️")
                else:
                    st.error("Needs serious improvement ❗")

                st.markdown("---")

                # -----------------------------
                # SUMMARY
                # -----------------------------
                st.markdown("## 📊 Financial Summary")

                col1, col2, col3 = st.columns(3)
                col1.metric("💰 Income", f"₹{income}")
                col2.metric("💸 Expenses", f"₹{expenses}")
                col3.metric("🧠 Score", f"{score}/100")

                st.markdown("---")

                # -----------------------------
                # AI REPORT
                # -----------------------------
                st.markdown("## 📄 Detailed Financial Report")
                st.markdown(result, unsafe_allow_html=True)

                st.markdown("---")

                # -----------------------------
                # LIFE EVENT
                # -----------------------------
                st.markdown("## 🎯 Life Event Advice")

                if event == "Marriage":
                    st.info("💍 Plan wedding budget and avoid risky investments.")
                elif event == "New Baby":
                    st.info("👶 Get health insurance and start child education fund.")
                elif event == "Bonus":
                    st.info("💰 Invest bonus in SIP instead of spending.")
                elif event == "Job Change":
                    st.info("💼 Maintain emergency fund during transition.")
                elif event == "Salary Hike":
                    st.info("📈 Increase your SIP investments instead of lifestyle expenses.")
                elif event == "Job Loss":
                    st.warning("⚠️ Focus on survival. Cut expenses and use emergency fund.")
                elif event == "Buying House":
                    st.info("🏠 Plan for down payment and avoid over-loaning.")
                elif event == "Child Education":
                    st.info("🎓 Start long-term investment plans like SIP in equity funds.")
                elif event == "Medical Emergency":
                    st.warning("🏥 Ensure you have health insurance and emergency funds.")
                elif event == "Retirement Planning":
                    st.info("🧓 Invest in long-term instruments like NPS and mutual funds.")
                elif event == "Inheritance":
                    st.info("💰 Invest wisely and avoid impulsive spending.")
                else:
                    st.info("No specific life event selected.")

                st.markdown("---")

                # -----------------------------
                # FIRE PLANNER (FINAL PERFECT)
                # -----------------------------
                st.markdown("## 🔥 Goal-Based FIRE Planner")

                if goal_amount > 0:

                    required_sip = calculate_required_sip(goal_amount, 12, years)
                    required_sip = int(required_sip)  # FIXED rounding

                    monthly_savings = income - expenses

                    st.write(f"🎯 Goal: {goal}")
                    st.write(f"💰 Target Amount: ₹{goal_amount:,}")
                    st.write(f"⏳ Time: {years} years")
                    st.write(f"💵 Your Monthly Savings: ₹{monthly_savings:,}")

                    st.success(f"👉 Required SIP: ₹{required_sip:,}/month")

                    # ✅ PERFECT LOGIC
                    if required_sip > monthly_savings:
                        gap = required_sip - monthly_savings
                        st.error(f"❌ Goal NOT achievable. You need ₹{gap:,} more per month.")
                    else:
                        surplus = monthly_savings - required_sip
                        st.success(f"✅ Goal achievable! You will still save ₹{surplus:,}/month.")

                else:
                    st.info("Enter a goal amount to calculate SIP.")

                st.markdown("---")

                # -----------------------------
                # CHART
                # -----------------------------
                st.markdown("## 📊 Expense vs Savings")

                savings_calc = income - expenses

                fig, ax = plt.subplots()
                ax.pie([expenses, savings_calc], labels=['Expenses', 'Savings'], autopct='%1.1f%%')

                st.pyplot(fig)

                st.markdown("---")

                # -----------------------------
                # DOWNLOAD
                # -----------------------------
                st.download_button("📄 Download Report", result)

                st.markdown("---")
                st.markdown("💡 *AI-generated guidance. Not financial advice.*")

            except Exception as e:
                st.error(f"Error: {e}")