import unittest
from unittest.mock import MagicMock, patch
from app.services.expenseservice import ExpenseService

class TestExpenseService(unittest.TestCase):

    def setUp(self):
        with patch('app.utils.csvmanager.CSVManager') as MockManager:
            self.mock_db = MockManager.return_value
            self.service = ExpenseService(db_path="test_expenses.csv")
            self.service.db = self.mock_db

    def test_add_expense_success(self):
        self.mock_db.get_next_id.return_value = 1
        self.mock_db.save.return_value = True
        self.service.add_expense("Market", 150.5)
        self.mock_db.save.assert_called_once()
        saved_data = self.mock_db.save.call_args[0][0]
        self.assertEqual(saved_data['description'], "Market")
        self.assertEqual(saved_data['amount'], 150.5)

    def test_delete_expense_success(self):
        self.mock_db.delete.return_value = True
        self.service.delete_expense(1)
        self.mock_db.delete.assert_called_with("id", 1)

    def test_delete_expense_fail(self):
        self.mock_db.delete.return_value = False
        self.service.delete_expense(999)
        self.mock_db.delete.assert_called_with("id", 999)

    def test_update_expense_not_found(self):
        self.mock_db.get_all.return_value = []
        result = self.service.update_expense(1, "amount", 200)
        self.assertFalse(result)

    def test_display_summary_all(self):
        self.mock_db.get_all.return_value = [
            {"id": 1, "description": "A", "amount": 100, "date": "2023-01-01"},
            {"id": 2, "description": "B", "amount": 200, "date": "2023-02-01"}
        ]
        self.service.display_summary()
        self.mock_db.get_all.assert_called()

    @patch('app.models.expensemodel.Expense.from_dict')
    def test_list_expenses_empty(self, mock_from_dict):
        self.mock_db.get_all.return_value = []
        self.service.list_expenses()
        mock_from_dict.assert_not_called()

if __name__ == '__main__':
    unittest.main()