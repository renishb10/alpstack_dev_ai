#!/usr/bin/env python
import sys
import warnings
import os
from datetime import datetime

from alpstack_dev_ai.crew import AlpstackDevAI

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# Create output directory if it doesn't exist
os.makedirs('output', exist_ok=True)

requirements = """
A simple monthly budget management system.
The system should allow users to create a budget with a fixed monthly income.
The system should allow users to add expense categories (e.g., rent, food, utilities, entertainment).
The system should allow users to record expenses in a category, with an amount and date.
The system should calculate the total spent in each category for the month.
The system should calculate the total remaining budget for the month.
The system should be able to report expenses by category at any point in time.
The system should be able to list all expenses recorded over time.
The system should prevent the user from recording an expense that exceeds the total available budget.
The system should allow the user to reset or start a new month’s budget.
"""
module_name = "budget.py"
class_name = "Budget"



def run():
    """
    Run the research crew.
    """
    inputs = {
        'requirements': requirements,
        'module_name': module_name,
        'class_name': class_name
    }

    # Create and run the crew
    result = AlpstackDevAI().crew().kickoff(inputs=inputs)


if __name__ == "__main__":
    run()