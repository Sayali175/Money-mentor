import streamlit as st
import matplotlib.pyplot as plt
from money_mentor.crew import MoneyMentor
from money_mentor.finance_engine import (
    calculate_required_sip,
    advanced_health_score,
    get_asset_allocation,
    get_mutual_funds_by_category
)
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
        goal = st.text_input("Financial Goal")
        goal_amount = st.number_input("🎯 Goal Amount (₹)", min_value=0)
        years = st.slider("Years to Invest", 1, 30, 10)

    event = st.selectbox("Life Event", [
        "None", "Marriage", "New Baby", "Bonus", "Job Change",
        "Salary Hike", "Job Loss", "Buying House",
        "Child Education", "Medical Emergency",
        "Retirement Planning", "Inheritance"
    ])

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
                # CALCULATIONS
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

                score, breakdown = advanced_health_score(income, expenses, savings, debt)
                required_sip = int(calculate_required_sip(goal_amount, 12, years)) if goal_amount > 0 else 0
                monthly_savings = income - expenses
                allocation = get_asset_allocation(risk)
                funds = get_mutual_funds_by_category(risk)

                st.success("✅ Plan Generated Successfully!")

                # -----------------------------
                # TABS START HERE
                # -----------------------------
                tabs = st.tabs(["📊 Dashboard", "🔥 FIRE Planner", "📈 Investments", "🧠 Health Score"])

                # -----------------------------
                # TAB 1: DASHBOARD
                # -----------------------------
                with tabs[0]:
                    st.markdown("## 📊 Financial Summary")

                    col1, col2, col3 = st.columns(3)
                    col1.metric("💰 Income", f"₹{income}")
                    col2.metric("💸 Expenses", f"₹{expenses}")
                    col3.metric("🧠 Score", f"{score}/100")

                    st.markdown("## 📄 AI Financial Report")
                    st.markdown(result, unsafe_allow_html=True)

                # -----------------------------
                # TAB 2: FIRE PLANNER
                # -----------------------------
                with tabs[1]:
                    st.markdown("## 🔥 FIRE Planner")

                    st.write(f"🎯 Goal: {goal}")
                    st.write(f"💰 Target Amount: ₹{goal_amount:,}")
                    st.write(f"⏳ Time: {years} years")
                    st.write(f"💵 Monthly Savings: ₹{monthly_savings:,}")
                    st.write(f"✔ Savings Ratio: {round((monthly_savings/income)*100, 2)}%")

                    st.success(f"👉 Required SIP: ₹{required_sip:,}/month")

                    if required_sip > monthly_savings:
                        gap = required_sip - monthly_savings
                        st.error(f"❌ Goal NOT achievable. Need ₹{gap:,} more/month")
                    else:
                        surplus = monthly_savings - required_sip
                        st.success(f"✅ Goal achievable! Extra ₹{surplus:,}/month")

                # -----------------------------
                # TAB 3: INVESTMENTS
                # -----------------------------
                with tabs[2]:
                    st.markdown("## 📊 Asset Allocation")

                    col1, col2, col3 = st.columns(3)
                    col1.metric("📈 Equity", f"{allocation['Equity']}%")
                    col2.metric("🏦 Debt", f"{allocation['Debt']}%")
                    col3.metric("🥇 Gold", f"{allocation['Gold']}%")

                    labels = list(allocation.keys())
                    values = list(allocation.values())

                    fig2, ax2 = plt.subplots()
                    ax2.pie(values, labels=labels, autopct='%1.1f%%')
                    st.pyplot(fig2)

                    st.markdown("## 📈 Mutual Funds")

                    for category, fund_list in funds.items():
                        st.markdown(f"### {category}")
                        for fund in fund_list:
                            st.write(f"✅ {fund}")

                    st.markdown("## 💡 Why These Funds?")

                    if risk == "low":
                        st.info("Focus on safety and stable returns.")
                    elif risk == "medium":
                        st.info("Balanced growth with moderate risk.")
                    else:
                        st.info("High growth potential with higher risk.")

                # -----------------------------
                # TAB 4: HEALTH SCORE
                # -----------------------------
                with tabs[3]:
                    st.markdown("## 🧠 Health Score")

                    st.metric("Score", f"{score}/100")

                    for key, value in breakdown.items():
                        st.write(f"✔ {key}: {value}")

                    if score >= 80:
                        st.success("Excellent Financial Health 🚀")
                    elif score >= 60:
                        st.warning("Good, but can improve ⚠️")
                    else:
                        st.error("Needs improvement ❗")

                # -----------------------------
                # EXTRA CHART
                # -----------------------------
                st.markdown("## 📊 Expense vs Savings")

                fig, ax = plt.subplots()
                ax.pie([expenses, monthly_savings], labels=['Expenses', 'Savings'], autopct='%1.1f%%')
                st.pyplot(fig)

                # -----------------------------
                # DOWNLOAD
                # -----------------------------
                st.download_button("📄 Download Report", result)

                st.markdown("---")
                st.markdown("💡 *AI-generated guidance. Not financial advice.*")

            except Exception as e:
                st.error(f"Error: {e}")