from sqlalchemy import Column, Integer, Float, String, ForeignKey, UniqueConstraint
from app.database import Base


class Budget(Base):
    __tablename__ = "budgets"

    id = Column(Integer, primary_key=True, index=True)
    month = Column(String, nullable=False)  # format: YYYY-MM

    amount = Column(Float, nullable=False)

    user_id = Column(Integer, ForeignKey("users.id"))
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=True)

    __table_args__ = (
        UniqueConstraint("user_id", "month", "category_id"),
    )
