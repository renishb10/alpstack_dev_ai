import gradio as gr
from budget import Budget

budget = None

def create_budget(monthly_income):
    global budget
    budget = Budget(monthly_income)
    return f"Budget created with income: {monthly_income}"

def add_category(category_name):
    if budget:
        try:
            budget.add_expense_category(category_name)
            return f"Category '{category_name}' added."
        except ValueError as e:
            return str(e)
    return "Please create a budget first."

def record_expense(category_name, amount, date):
    if budget:
        try:
            budget.record_expense(category_name, amount, date)
            return f"Recorded {amount} in '{category_name}' on {date}."
        except ValueError as e:
            return str(e)
    return "Please create a budget first."

def report_expenses():
    if budget:
        return budget.report_expenses_by_category()
    return "Please create a budget first."

def list_expenses():
    if budget:
        return budget.list_all_expenses()
    return "Please create a budget first."

def remaining_budget():
    if budget:
        return f"Remaining budget: {budget.total_remaining_budget()}"
    return "Please create a budget first."

def reset_budget(new_income):
    if budget:
        budget.reset_budget(new_income)
        return f"Budget reset with new income: {new_income}"
    return "Please create a budget first."

with gr.Blocks() as demo:
    gr.Markdown("## Monthly Budget Management System")

    monthly_income = gr.Number(label="Monthly Income", value=0)
    gr.Button("Create Budget").click(create_budget, monthly_income)

    category_name = gr.Textbox(label="Expense Category")
    gr.Button("Add Category").click(add_category, category_name)

    expense_category = gr.Textbox(label="Record Expense in Category")
    expense_amount = gr.Number(label="Expense Amount", value=0)
    expense_date = gr.Textbox(label="Expense Date (YYYY-MM-DD)")
    gr.Button("Record Expense").click(record_expense, [expense_category, expense_amount, expense_date])

    gr.Button("Report Expenses by Category").click(report_expenses)
    gr.Button("List All Expenses").click(list_expenses)
    gr.Button("Check Remaining Budget").click(remaining_budget)

    new_monthly_income = gr.Number(label="New Monthly Income")
    gr.Button("Reset Budget").click(reset_budget, new_monthly_income)

demo.launch()