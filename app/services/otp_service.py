from datetime import datetime, timedelta
from sqlalchemy.orm import Session

from app.models.otp import OTP
from app.utils.otp_generator import generate_otp


def create_otp(email: str, db: Session):

    otp_code = generate_otp()

    expires = datetime.utcnow() + timedelta(minutes=5)

    otp = OTP(
        email=email,
        otp_code=otp_code,
        expires_at=expires
    )

    db.add(otp)
    db.commit()

    return otp_code

def verify_otp(email: str, otp_code: str, db: Session):

    otp = db.query(OTP).filter(
        OTP.email == email,
        OTP.otp_code == otp_code
    ).first()

    if not otp:
        return False

    if otp.expires_at < datetime.utcnow():
        return False

    return True