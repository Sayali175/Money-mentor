#!/usr/bin/env python
import sys
import warnings
from datetime import datetime

from money_mentor.crew import MoneyMentor

from dotenv import load_dotenv
import os

load_dotenv()

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# ============================
# MAIN RUN FUNCTION
# ============================

def run():
    """
    Run the AI Money Mentor system.
    """

    inputs = {
        "income": "60000",
        "expenses": "35000",
        "age": "22",
        "risk_appetite": "medium",
        "financial_goal": "buy a house",
        "current_year": str(datetime.now().year)
    }

    try:
        result = MoneyMentor().crew().kickoff(inputs=inputs)

        print("\n==============================")
        print("💰 AI MONEY MENTOR OUTPUT")
        print("==============================\n")

        print(result)

    except Exception as e:
        raise Exception(f"Error while running AI Money Mentor: {e}")


# ============================
# TRAIN FUNCTION (OPTIONAL)
# ============================

def train():
    inputs = {
        "income": "60000",
        "expenses": "35000",
        "age": "22",
        "risk_appetite": "medium",
        "financial_goal": "retirement planning",
        "current_year": str(datetime.now().year)
    }

    try:
        MoneyMentor().crew().train(
            n_iterations=int(sys.argv[1]),
            filename=sys.argv[2],
            inputs=inputs
        )

    except Exception as e:
        raise Exception(f"Error while training: {e}")


# ============================
# REPLAY FUNCTION
# ============================

def replay():
    try:
        MoneyMentor().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"Error while replaying: {e}")


# ============================
# TEST FUNCTION
# ============================

def test():
    inputs = {
        "income": "50000",
        "expenses": "30000",
        "age": "25",
        "risk_appetite": "low",
        "financial_goal": "save tax",
        "current_year": str(datetime.now().year)
    }

    try:
        MoneyMentor().crew().test(
            n_iterations=int(sys.argv[1]),
            eval_llm=sys.argv[2],
            inputs=inputs
        )

    except Exception as e:
        raise Exception(f"Error while testing: {e}")


# ============================
# TRIGGER FUNCTION (API READY)
# ============================

def run_with_trigger():
    import json

    if len(sys.argv) < 2:
        raise Exception("No trigger payload provided.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload")

    inputs = {
        "income": trigger_payload.get("income", ""),
        "expenses": trigger_payload.get("expenses", ""),
        "age": trigger_payload.get("age", ""),
        "risk_appetite": trigger_payload.get("risk_appetite", ""),
        "financial_goal": trigger_payload.get("goal", ""),
        "current_year": str(datetime.now().year)
    }

    try:
        result = MoneyMentor().crew().kickoff(inputs=inputs)
        return result

    except Exception as e:
        raise Exception(f"Error in trigger execution: {e}")


# ============================
# ENTRY POINT
# ============================

if __name__ == "__main__":
    run()