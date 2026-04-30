from pydantic import BaseModel, Field
from typing import Optional
from datetime import date

class Loan(BaseModel):
    id: Optional[int] = None
    book_id: int
    user_name: str = Field(..., min_length=1, max_length=100)
    loan_date: date
    return_date: Optional[date] = None
    returned: bool = False