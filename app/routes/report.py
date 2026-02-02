from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models.expense import Expense
from app.models.category import Category
from app.core.dependencies import get_current_user

from datetime import date
import calendar

router = APIRouter(prefix="/reports", tags=["Reports"])

@router.get("/monthly")
def monthly_report(
    year: int,         # e.g., 2026
    month: int,        # e.g., 2 for February
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """
    Generates a monthly expense summary grouped by category.
    """

    # --- Step 1: Compute the first and last day of the month ---
    start_date = date(year, month, 1)  # e.g., 2026-02-01
    last_day = calendar.monthrange(year, month)[1]  # e.g., 28
    end_date = date(year, month, last_day)         # e.g., 2026-02-28

    # --- Step 2: Query expenses for the current user in the date range ---
    results = (
        db.query(
            Category.name,
            func.sum(Expense.amount).label("total")
        )
        .join(Category, Category.id == Expense.category_id)
        .filter(
            Expense.user_id == current_user.id,
            Expense.date >= start_date,
            Expense.date <= end_date
        )
        .group_by(Category.name)
        .all()
    )

    # --- Step 3: Compute total spent ---
    total_spent = sum(r.total for r in results)

    # --- Step 4: Return structured response ---
    return {
        "year": year,
        "month": month,
        "total_spent": total_spent,
        "by_category": [
            {"category": r.name, "amount": r.total}
            for r in results
        ]
    }

@router.get("/yearly/{year}")
def yearly_report(
    year: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    results = (
        db.query(
            func.strftime("%Y-%m", Expense.date).label("month"),
            func.sum(Expense.amount).label("total")
        )
        .filter(
            Expense.user_id == current_user.id,
            func.strftime("%Y", Expense.date) == str(year)
        )
        .group_by("month")
        .order_by("month")
        .all()
    )

    return {
        "year": year,
        "monthly_breakdown": [
            {"month": r.month, "total": r.total}
            for r in results
        ]
    }
