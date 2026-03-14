from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from datetime import datetime
from app.database import Base

class Group(Base):

    __tablename__ = "groups"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)

    created_by = Column(Integer, ForeignKey("users.id"))

    created_at = Column(DateTime, default=datetime.utcnow)
    
class GroupMember(Base):

    __tablename__ = "group_members"

    id = Column(Integer, primary_key=True)

    group_id = Column(Integer, ForeignKey("groups.id"))

    user_id = Column(Integer, ForeignKey("users.id"))

    role = Column(String, default="member")    