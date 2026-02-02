from pydantic import BaseModel
from datetime import date


class ExpenseCreate(BaseModel):
    amount: float
    date: date
    category_id: int


class ExpenseResponse(BaseModel):
    id: int
    amount: float
    date: date
    category_id: int

    class Config:
        from_attributes = True
