from dataclasses import dataclass, field
from datetime import datetime
import uuid

@dataclass
class Expense:
    amount: float
    category: str
    description: str
    date: str = field(default_factory=lambda: datetime.today().strftime('%Y-%m-%d'))
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])

    def to_dict(self):
        return {
            "id": self.id,
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date
        }