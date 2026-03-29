import streamlit as st
import matplotlib.pyplot as plt
from money_mentor.crew import MoneyMentor
from money_mentor.finance_engine import (
    calculate_required_sip,
    advanced_health_score,
    get_asset_allocation,
    get_mutual_funds_by_category,
    calculate_tax_old_regime,
    calculate_tax_new_regime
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

# -----------------------------
# COUPLE INPUT
# -----------------------------
st.markdown("## 👩‍❤️‍👨 Couple Financial Details")

c1, c2 = st.columns(2)

with c1:
    income_1 = st.number_input("Partner 1 Income (₹)", min_value=0)
    expenses_1 = st.number_input("Partner 1 Expenses (₹)", min_value=0)

with c2:
    income_2 = st.number_input("Partner 2 Income (₹)", min_value=0)
    expenses_2 = st.number_input("Partner 2 Expenses (₹)", min_value=0)

# -----------------------------
# TAX INPUT
# -----------------------------
st.markdown("## 🧾 Tax Details")
annual_income = st.number_input("Annual Income (₹)", min_value=0)
deductions = st.number_input("Deductions (₹)", min_value=0)

st.markdown("---")

# -----------------------------
# BUTTON
# -----------------------------
if st.button("🚀 Generate Financial Plan"):

    if income == 0 or expenses == 0:
        st.error("⚠️ Please enter valid Income and Expenses")

    else:
        try:
            with st.spinner("Analyzing your finances..."):

                # -----------------------------
                # CALCULATIONS
                # -----------------------------
                monthly_savings = income - expenses
                combined_income = income_1 + income_2
                combined_expenses = expenses_1 + expenses_2
                combined_savings = combined_income - combined_expenses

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
                allocation = get_asset_allocation(risk)
                funds = get_mutual_funds_by_category(risk)

                st.success("✅ Plan Generated Successfully!")

                # -----------------------------
                # TABS
                # -----------------------------
                tabs = st.tabs([
                    "📊 Dashboard",
                    "🔥 FIRE Planner",
                    "📈 Investments",
                    "🧠 Health Score",
                    "🧾 Tax Wizard",
                    "👩‍❤️‍👨 Couple Planner"
                ])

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

                    # ONLY CHART HERE
                    st.markdown("## 📊 Expense vs Savings")

                    fig, ax = plt.subplots()
                    ax.pie(
                        [expenses, monthly_savings],
                        labels=['Expenses', 'Savings'],
                        autopct='%1.1f%%'
                    )
                    st.pyplot(fig)

                # -----------------------------
                # TAB 2: FIRE
                # -----------------------------
                with tabs[1]:
                    st.write(f"🎯 Goal: {goal}")
                    st.write(f"💰 Target: ₹{goal_amount:,}")
                    st.write(f"💵 Savings: ₹{monthly_savings:,}")

                    st.success(f"Required SIP: ₹{required_sip:,}")

                    if required_sip > monthly_savings:
                        st.error("❌ Goal NOT achievable")
                    else:
                        st.success("✅ Goal achievable")

                # -----------------------------
                # TAB 3: INVESTMENTS
                # -----------------------------
                with tabs[2]:
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Equity", f"{allocation['Equity']}%")
                    col2.metric("Debt", f"{allocation['Debt']}%")
                    col3.metric("Gold", f"{allocation['Gold']}%")

                    for cat, flist in funds.items():
                        st.markdown(f"### {cat}")
                        for f in flist:
                            st.write(f"✔ {f}")

                # -----------------------------
                # TAB 4: HEALTH
                # -----------------------------
                with tabs[3]:
                    st.metric("Score", f"{score}/100")
                    for k, v in breakdown.items():
                        st.write(f"{k}: {v}")

                # -----------------------------
                # TAB 5: TAX
                # -----------------------------
                with tabs[4]:
                    if annual_income > 0:
                        old_tax = calculate_tax_old_regime(annual_income, deductions)
                        new_tax = calculate_tax_new_regime(annual_income)

                        st.write(f"Old: ₹{int(old_tax):,}")
                        st.write(f"New: ₹{int(new_tax):,}")

                # -----------------------------
                # TAB 6: COUPLE (FIXED)
                # -----------------------------
                with tabs[5]:

                    st.markdown("## 👩‍❤️‍👨 Couple Planner")

                    if combined_income == 0:
                        st.warning("⚠️ Enter partner income")
                    else:
                        st.metric("Combined Income", f"₹{combined_income:,}")
                        st.metric("Combined Savings", f"₹{combined_savings:,}")

                        savings_ratio = (combined_savings / combined_income) * 100
                        st.write(f"Savings Ratio: {round(savings_ratio,2)}%")

                        # SIP SPLIT FIXED
                        if goal_amount > 0 and combined_income > 0:
                            total_sip = int(calculate_required_sip(goal_amount, 12, years))

                            share_1 = (income_1 / combined_income) * total_sip
                            share_2 = (income_2 / combined_income) * total_sip

                            st.write(f"Partner 1 SIP: ₹{int(share_1):,}")
                            st.write(f"Partner 2 SIP: ₹{int(share_2):,}")

                # -----------------------------
                # DOWNLOAD
                # -----------------------------
                st.download_button("📄 Download Report", result)

        except Exception as e:
            st.error(f"Error: {e}")