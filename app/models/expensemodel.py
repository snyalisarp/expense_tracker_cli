from dataclasses import dataclass, field
from datetime import datetime, timezone

@dataclass
class Expense:
    expense_id: int
    expense_description: str
    amount: float
    date: str = field(default_factory=lambda: datetime
                            .now()
                            .astimezone()
                            .strftime("%d-%m-%Y"))
    

    def __post_init__(self):
        if self.expense_description.strip() == '':
            raise ValueError("Expense must have a description")
    
    def to_dict(self):
        return {
            "id": self.expense_id,
            "description": self.expense_description,
            "amount": self.amount,
            "date": self.date
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            expense_id=data["id"],
            expense_description=data["description"],
            amount=float(data["amount"]),
            date=data["date"]
        )


if __name__ == '__main__':
    expense = Expense(1,"test",23)
    print(expense)
    print(int(expense.date.split('-')[1]))