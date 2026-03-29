def calculate_health_score(income, expenses):
    income = float(income)
    expenses = float(expenses)

    savings = income - expenses
    savings_ratio = savings / income

    score = 0

    # 1. Emergency Fund (20)
    if savings >= income * 0.2:
        score += 20
    elif savings >= income * 0.1:
        score += 10

    # 2. Savings Ratio (20)
    if savings_ratio >= 0.3:
        score += 20
    elif savings_ratio >= 0.2:
        score += 15
    elif savings_ratio >= 0.1:
        score += 10

    # 3. Expense Control (20)
    if expenses < income * 0.7:
        score += 20
    elif expenses < income * 0.9:
        score += 10

    # 4. Investment readiness (20)
    if savings > 10000:
        score += 20
    elif savings > 5000:
        score += 10

    # 5. Risk buffer (10)
    if savings > 0:
        score += 10

    # 6. Basic discipline (10)
    if income > expenses:
        score += 10

        return score

def calculate_sip(monthly, rate, years):
    r = rate / 12 / 100
    n = years * 12
    return monthly * (((1+r)**n - 1) / r) * (1+r)

def calculate_required_sip(goal_amount, rate, years):
    r = rate / 12 / 100
    n = years * 12

    sip = goal_amount / (((1 + r)**n - 1) / r * (1 + r))
    return sip

def advanced_health_score(income, expenses, savings, debt):
    score = 0
    breakdown = {}

    # 1. Emergency Fund (20)
    if savings >= expenses * 6:
        score += 20
        breakdown["Emergency Fund"] = "Excellent"
    elif savings >= expenses * 3:
        score += 15
        breakdown["Emergency Fund"] = "Good"
    else:
        breakdown["Emergency Fund"] = "Needs Improvement"

    # 2. Savings Ratio (20)
    savings_ratio = (income - expenses) / income if income > 0 else 0
    if savings_ratio >= 0.3:
        score += 20
        breakdown["Savings Ratio"] = "Excellent"
    elif savings_ratio >= 0.2:
        score += 15
        breakdown["Savings Ratio"] = "Good"
    else:
        breakdown["Savings Ratio"] = "Low"

    # 3. Expense Control (15)
    if expenses < income * 0.6:
        score += 15
        breakdown["Expense Control"] = "Good"
    else:
        breakdown["Expense Control"] = "High Spending"

    # 4. Debt Health (15)
    if debt < income * 0.3:
        score += 15
        breakdown["Debt Health"] = "Healthy"
    else:
        breakdown["Debt Health"] = "Risky"

    # 5. Investment Readiness (15)
    if (income - expenses) > 10000:
        score += 15
        breakdown["Investment Readiness"] = "Strong"
    else:
        breakdown["Investment Readiness"] = "Moderate"

    # 6. Financial Discipline (15)
    if income > expenses:
        score += 15
        breakdown["Discipline"] = "Good"
    else:
        breakdown["Discipline"] = "Poor"

    return score, breakdown
    