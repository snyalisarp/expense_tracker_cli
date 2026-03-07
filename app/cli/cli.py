import argparse
import sys
from app.services.expenseservice import ExpenseService

def main():
    service = ExpenseService()
    parser = argparse.ArgumentParser(description="Expense Tracker CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    parser_add = subparsers.add_parser("add", help="Add a new expense")
    parser_add.add_argument("--description", required=True, help="Description of the expense")
    parser_add.add_argument("--amount", type=float, required=True, help="Amount of the expense")

    # List command
    subparsers.add_parser("list", help="List all expenses")

    # Summary command
    parser_summary = subparsers.add_parser("summary", help="Show total summary")
    parser_summary.add_argument("--month", type=int, choices=range(1, 13), help="Month (1-12) for summary")

    # Delete command
    parser_delete = subparsers.add_parser("delete", help="Delete an expense")
    parser_delete.add_argument("--id", type=int, required=True, help="ID of the expense to delete")

    # Update command
    parser_update = subparsers.add_parser("update", help="Update an existing expense")
    parser_update.add_argument("--id", type=int, required=True, help="ID of the expense to update")
    parser_update.add_argument("--field", choices=["description", "amount"], required=True, help="Field to update")
    parser_update.add_argument("--value", required=True, help="New value for the field")

    args = parser.parse_args()

    if args.command == "add":
        try:
            service.add_expense(args.description, args.amount)
        except Exception as e:
            print(f"ERROR!!! Expense couldn't generated: {e}")
    
    elif args.command == "list":
        service.list_expenses()
    
    elif args.command == "summary":
        service.display_summary(month=args.month)
    
    elif args.command == "delete":
        service.delete_expense(args.id)
    
    elif args.command == "update":
        value = float(args.value) if args.field == "amount" else args.value
        service.update_expense(args.id, args.field, value)
    
    else:
        parser.print_help()