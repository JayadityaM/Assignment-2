from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models.budget import Budget
from app.models.expense import Expense
from app.schemas.budget import BudgetCreate, BudgetResponse
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/budgets", tags=["Budgets"])


@router.post("/", response_model=BudgetResponse)
def create_budget(
    budget: BudgetCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    new_budget = Budget(
        month=budget.month,
        amount=budget.amount,
        category_id=budget.category_id,
        user_id=current_user.id
    )

    db.add(new_budget)
    db.commit()
    db.refresh(new_budget)

    return new_budget


@router.get("/{month}")
def check_budget(
    month: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    budgets = db.query(Budget).filter(
        Budget.user_id == current_user.id,
        Budget.month == month
    ).all()

    results = []

    for budget in budgets:
        query = db.query(func.sum(Expense.amount)).filter(
            Expense.user_id == current_user.id,
            func.strftime("%Y-%m", Expense.date) == month
        )

        if budget.category_id:
            query = query.filter(Expense.category_id == budget.category_id)

        total_spent = query.scalar() or 0

        results.append({
            "budget_id": budget.id,
            "limit": budget.amount,
            "spent": total_spent,
            "exceeded": total_spent > budget.amount
        })

    return results
