from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from datetime import datetime
from app.database import Base

class Comment(Base):

    __tablename__ = "comments"

    id = Column(Integer, primary_key=True)

    expense_id = Column(Integer, ForeignKey("expenses.id"))

    user_id = Column(Integer, ForeignKey("users.id"))

    parent_comment_id = Column(Integer, nullable=True)

    content = Column(String)

    created_at = Column(DateTime, default=datetime.utcnow)

    updated_at = Column(DateTime, default=datetime.utcnow)