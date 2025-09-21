```python
# budget.py

class Budget:
    """A class to manage monthly budgets and expenses."""

    def __init__(self, monthly_income: float):
        """
        Initializes a new budget with a specified monthly income.
        
        Args:
            monthly_income (float): The fixed monthly income for the budget.
        """
        self.monthly_income = monthly_income
        self.expense_categories = {}  # To hold categories and expenses
        self.total_expenses = 0.0
        self.expenses_list = []  # List of all recorded expenses
        self.is_reset = False  # Flag to indicate if budget is reset

    def add_expense_category(self, category_name: str):
        """
        Adds a new expense category to the budget.
        
        Args:
            category_name (str): The name of the expense category.
        """
        if category_name not in self.expense_categories:
            self.expense_categories[category_name] = []
        else:
            raise ValueError(f"Category '{category_name}' already exists.")

    def record_expense(self, category_name: str, amount: float, date: str):
        """
        Records an expense in the specified category if it does not exceed the budget.
        
        Args:
            category_name (str): The category where the expense is recorded.
            amount (float): The amount of the expense.
            date (str): The date when the expense occurred.
            
        Raises:
            ValueError: If the expense exceeds the available budget.
        """
        if category_name not in self.expense_categories:
            raise ValueError(f"Category '{category_name}' does not exist.")
        
        if self.total_remaining_budget() >= amount:
            self.expense_categories[category_name].append((amount, date))
            self.expenses_list.append((category_name, amount, date))
            self.total_expenses += amount
        else:
            raise ValueError("Expense exceeds total available budget.")

    def total_spent_in_category(self, category_name: str) -> float:
        """
        Calculates the total spent in a specific category.
        
        Args:
            category_name (str): The category to calculate total spending for.
        
        Returns:
            float: Total amount spent in the specified category.
        """
        if category_name in self.expense_categories:
            return sum(amount for amount, _ in self.expense_categories[category_name])
        return 0.0

    def total_remaining_budget(self) -> float:
        """
        Calculates the total budget remaining for the month.
        
        Returns:
            float: Remaining budget for the month.
        """
        return self.monthly_income - self.total_expenses

    def report_expenses_by_category(self) -> dict:
        """
        Reports expenses by category, returning a summary.
        
        Returns:
            dict: A dictionary with category names as keys and total expenses as values.
        """
        report = {}
        for category in self.expense_categories:
            report[category] = self.total_spent_in_category(category)
        return report

    def list_all_expenses(self) -> list:
        """
        Returns a list of all recorded expenses over time.
        
        Returns:
            list: A list of all recorded expenses with their details.
        """
        return self.expenses_list

    def reset_budget(self, new_income: float):
        """
        Resets the budget for a new month with a new income.
        
        Args:
            new_income (float): The new monthly income for the budget.
        """
        self.monthly_income = new_income
        self.expense_categories.clear()
        self.total_expenses = 0.0
        self.expenses_list = []
        self.is_reset = True
```

This detailed design for a budget management system encapsulates the functionalities described in the requirements. Each method is clearly defined with input arguments, return values, and potential exceptions, ensuring that developers will have a solid understanding of how to implement and test the Budget class effectively.