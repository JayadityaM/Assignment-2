from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.database import engine, Base
from app.routes import auth, category, expense, budget, report



Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Expense Tracker API",
)

app.include_router(auth.router)
app.include_router(category.router)
app.include_router(expense.router)
app.include_router(budget.router)
app.include_router(report.router)


@app.get("/")
def root():
    return {"message": "Expense Tracker API is running"}
