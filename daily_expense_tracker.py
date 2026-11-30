class Expense:
    def __init__(self, title, category, amount):
        self.title = title
        self.category = category
        self.amount = amount

    def show_expense(self):
        print(self.title, "-", self.category, "- Rs.", self.amount)


class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        self.expenses.append(expense)
        print("Expense added successfully!")

    def show_expenses(self):
        if not self.expenses:
            print("No expenses added yet.")
            return

        print("\nYour Expenses:")
        for expense in self.expenses:
            expense.show_expense()

    def total_expense(self):
        total = 0
        for expense in self.expenses:
            total += expense.amount
        print("\nTotal Expense: Rs.", total)


if __name__ == "__main__":
    tracker = ExpenseTracker()

    expense1 = Expense("Lunch", "Food", 120)
    expense2 = Expense("Bus Ticket", "Travel", 40)
    expense3 = Expense("Notebook", "Study", 80)

    tracker.add_expense(expense1)
    tracker.add_expense(expense2)
    tracker.add_expense(expense3)

    tracker.show_expenses()
    tracker.total_expense()
