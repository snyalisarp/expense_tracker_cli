from app.models.expensemodel import Expense
from app.utils.csvmanager import CSVManager


class ExpenseService:
    def __init__(self, db_path: str = "expenses.csv"):
        self.db = CSVManager(db_path, fieldnames=["id", "description", 
                                                  "amount", "date"])
    
    def add_expense(self, description: str, amount: int | float):
        new_expense = Expense(
            expense_id=self.db.get_next_id(),
            expense_description=description,
            amount=amount
        )

        if self.db.save(new_expense.to_dict()):
            print(f"New expense added successfully. ID: {new_expense.expense_id}")
    
    def update_expense(self, expense_id: int, 
                       expense_field: str, 
                       new_value: str | int):
        expenses = self.db.get_all()

        target_expense = next((expense for expense in expenses if str(expense.get('id')) == str(expense_id)), None)
        
        if not target_expense:
            print(f"Error!!! Expense ID: {expense_id} not found")
            return False
        
        target_expense[expense_field] = new_value
        if self.db.save(target_expense):
            print(f"Expense with ID: {target_expense["id"]} with field: {expense_field} succesfully updated value: {new_value}")
    
    def list_expenses(self):
        expenses = [Expense.from_dict(e) for e in self.db.get_all()]
        if not expenses:
            print("No expense found to display.")
            return
        
        print(f"\n{'ID':<5} {'Date':<15} {'Description':<30} {'Amount'}")
        print('-'*70)
        for e in expenses:
            print(f"{e.expense_id:<5} {e.date:<15} {e.expense_description:<30} ${e.amount}")
    
    def display_summary(self, month: int = None):
        all_data = self.db.get_all()
        if month:
            MONTH_DICT: dict[int, str] = {
                1: "January", 2: "February", 3: "March", 4: "April",
                5: "May", 6: "June", 7: "July", 8: "August",
                9: "September", 10: "October", 11: "November", 12: "December"
                }
            expenses = [
                Expense.from_dict(e).amount 
                for e in all_data 
                if int(e.get('date').split('-')[1]) == month
                ]
            print(f"Total expenses for {MONTH_DICT[month]}: ${sum(expenses)}")
        else:
            expenses = [Expense.from_dict(e).amount for e in all_data]
            print(f"Total expenses: ${sum(expenses)}")
    
    def delete_expense(self, expense_id: int):
        if self.db.delete("id", expense_id):
            print(f"Expense {expense_id} deleted successfully")
        else:
            print(f"Error: The expense with ID {expense_id} could not be found or deleted")

