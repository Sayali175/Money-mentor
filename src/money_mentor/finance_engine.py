def calculate_health_score(income, expenses):
    income = float(income)
    expenses = float(expenses)

    monthly_savings = income - expenses
    savings_ratio = monthly_savings / income if income > 0 else 0

    score = 0

    # 1. Emergency Fund (20)
    if monthly_savings >= income * 0.2:
        score += 20
    elif monthly_savings >= income * 0.1:
        score += 10

    # 2. Savings Ratio (20)
    if savings_ratio >= 0.3:
        score += 20
        savings_status = "Excellent"

    elif savings_ratio >= 0.2:
        score += 15
        savings_status = "Good"
    elif savings_ratio >= 0.1:
        score += 10
        savings_status = "Low"          
    else:
        savings_score = 5
        savings_status = "Poor"

    # 3. Expense Control (20)
    if expenses < income * 0.7:
        score += 20
    elif expenses < income * 0.9:
        score += 10

    # 4. Investment readiness (20)
    if monthly_savings > 10000:
        score += 20
    elif monthly_savings > 5000:
        score += 10

    # 5. Risk buffer (10)
    if monthly_savings > 0:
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

def get_asset_allocation(risk):
    if risk == "low":
        return {"Equity": 30, "Debt": 60, "Gold": 10}

    elif risk == "medium":
        return {"Equity": 50, "Debt": 30, "Gold": 20}

    elif risk == "high":
        return {"Equity": 70, "Debt": 20, "Gold": 10}

def get_mutual_funds_by_category(risk):
    if risk == "low":
        return {
            "Equity": ["Large Cap Index Fund"],
            "Debt": ["HDFC Short Term Debt Fund", "SBI Liquid Fund"],
            "Gold": ["Gold ETF"]
        }

    elif risk == "medium":
        return {
            "Equity": ["Parag Parikh Flexi Cap Fund", "Axis Bluechip Fund"],
            "Debt": ["ICICI Prudential Bond Fund"],
            "Gold": ["Gold ETF"]
        }

    else:  # high
        return {
            "Equity": ["Mirae Asset Large Cap Fund", "Axis Bluechip Fund", "Parag Parikh Flexi Cap Fund"],
            "Debt": ["ICICI Corporate Bond Fund"],
            "Gold": ["Gold ETF"]
        }
    
def calculate_tax_old_regime(income, deductions):
    taxable_income = income - deductions

    tax = 0

    if taxable_income <= 250000:
        tax = 0
    elif taxable_income <= 500000:
        tax = (taxable_income - 250000) * 0.05
    elif taxable_income <= 1000000:
        tax = 12500 + (taxable_income - 500000) * 0.20
    else:
        tax = 112500 + (taxable_income - 1000000) * 0.30

    return max(tax, 0)


def calculate_tax_new_regime(income):
    tax = 0

    if income <= 300000:
        tax = 0
    elif income <= 600000:
        tax = (income - 300000) * 0.05
    elif income <= 900000:
        tax = 15000 + (income - 600000) * 0.10
    elif income <= 1200000:
        tax = 45000 + (income - 900000) * 0.15
    elif income <= 1500000:
        tax = 90000 + (income - 1200000) * 0.20
    else:
        tax = 150000 + (income - 1500000) * 0.30

    return tax
    