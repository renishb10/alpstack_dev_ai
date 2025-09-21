```
import unittest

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

class TestBudget(unittest.TestCase):
    def setUp(self):
        self.budget = Budget(1000.0)

    def test_initial_state(self):
        self.assertEqual(self.budget.monthly_income, 1000.0)
        self.assertEqual(self.budget.total_expenses, 0.0)
        self.assertEqual(self.budget.expense_categories, {})

    def test_add_expense_category(self):
        self.budget.add_expense_category('Food')
        self.assertIn('Food', self.budget.expense_categories)

    def test_add_existing_expense_category(self):
        self.budget.add_expense_category('Food')
        with self.assertRaises(ValueError):
            self.budget.add_expense_category('Food')

    def test_record_expense(self):
        self.budget.add_expense_category('Food')
        self.budget.record_expense('Food', 100.0, '2023-01-01')
        self.assertEqual(self.budget.total_spent_in_category('Food'), 100.0)
        self.assertEqual(self.budget.total_expenses, 100.0)

    def test_record_expense_exceeds_budget(self):
        self.budget.add_expense_category('Food')
        self.budget.record_expense('Food', 900.0, '2023-01-01')
        with self.assertRaises(ValueError):
            self.budget.record_expense('Food', 200.0, '2023-01-02')

    def test_total_remaining_budget(self):
        self.budget.add_expense_category('Food')
        self.budget.record_expense('Food', 400.0, '2023-01-01')
        self.assertEqual(self.budget.total_remaining_budget(), 600.0)

    def test_report_expenses_by_category(self):
        self.budget.add_expense_category('Food')
        self.budget.record_expense('Food', 300.0, '2023-01-01')
        self.budget.add_expense_category('Transport')
        self.budget.record_expense('Transport', 150.0, '2023-01-02')
        report = self.budget.report_expenses_by_category()
        self.assertEqual(report['Food'], 300.0)
        self.assertEqual(report['Transport'], 150.0)

    def test_list_all_expenses(self):
        self.budget.add_expense_category('Food')
        self.budget.record_expense('Food', 200.0, '2023-01-01')
        self.budget.record_expense('Food', 150.0, '2023-01-02')
        expenses = self.budget.list_all_expenses()
        self.assertEqual(len(expenses), 2)
        self.assertIn(('Food', 200.0, '2023-01-01'), expenses)
        self.assertIn(('Food', 150.0, '2023-01-02'), expenses)

    def test_reset_budget(self):
        self.budget.add_expense_category('Food')
        self.budget.record_expense('Food', 100.0, '2023-01-01')
        self.budget.reset_budget(1500.0)
        self.assertEqual(self.budget.monthly_income, 1500.0)
        self.assertEqual(self.budget.total_expenses, 0.0)
        self.assertEqual(self.budget.expense_categories, {})

if __name__ == '__main__':
    unittest.main()
```