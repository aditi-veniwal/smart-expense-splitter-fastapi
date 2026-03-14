from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.database import Base

class OTP(Base):

    __tablename__ = "otp_codes"

    id = Column(Integer, primary_key=True, index=True)

    email = Column(String, index=True)

    otp_code = Column(String)

    expires_at = Column(DateTime)

    attempt_count = Column(Integer, default=0)

    created_at = Column(DateTime, default=datetime.utcnow)