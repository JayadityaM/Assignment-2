from pydantic import BaseModel


class BudgetCreate(BaseModel):
    month: str  # YYYY-MM
    amount: float
    category_id: int | None = None


class BudgetResponse(BaseModel):
    id: int
    month: str
    amount: float
    category_id: int | None

    class Config:
        from_attributes = True
