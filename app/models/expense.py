from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from datetime import datetime
from app.database import Base

class Expense(Base):

    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True)

    group_id = Column(Integer, ForeignKey("groups.id"))

    paid_by = Column(Integer, ForeignKey("users.id"))

    amount = Column(Float)

    description = Column(String)

    split_type = Column(String)

    created_at = Column(DateTime, default=datetime.utcnow)
    
class ExpenseSplit(Base):

    __tablename__ = "expense_splits"

    id = Column(Integer, primary_key=True)

    expense_id = Column(Integer, ForeignKey("expenses.id"))

    user_id = Column(Integer, ForeignKey("users.id"))

    amount = Column(Float)    