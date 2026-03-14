from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.services.otp_service import create_otp
from app.services.email_service import send_otp_email
from app.schemas.otp_schema import OTPVerify
from app.services.otp_service import verify_otp
from app.schemas.user_schema import UserLogin
from app.utils.password import verify_password
from app.utils.jwt_handler import create_access_token
from app.database import get_db
from app.schemas.user_schema import UserSignup
from app.models.user import User
from app.utils.password import hash_password
from app.utils.auth_dependency import get_current_user
from fastapi.security import OAuth2PasswordRequestForm
from fastapi import Depends


router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/signup")
def signup(user: UserSignup, db: Session = Depends(get_db)):

    hashed = hash_password(user.password)

    new_user = User(
        name=user.name,
        email=user.email,
        password_hash=hashed
    )

    db.add(new_user)
    db.commit()

    otp = create_otp(user.email, db)

    send_otp_email(user.email, otp)

    return {"message": "User created. OTP sent to email"}


from app.schemas.otp_schema import OTPVerify
from app.services.otp_service import verify_otp


@router.post("/verify-otp")
def verify_user(data: OTPVerify, db: Session = Depends(get_db)):

    valid = verify_otp(data.email, data.otp, db)

    if not valid:
        return {"message": "Invalid or expired OTP"}

    user = db.query(User).filter(User.email == data.email).first()

    user.is_verified = True

    db.commit()

    return {"message": "Email verified successfully"}

@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    db_user = db.query(User).filter(User.email == form_data.username).first()

    if not db_user:
        return {"message": "User not found"}

    if not verify_password(form_data.password, db_user.password_hash):
        return {"message": "Incorrect password"}

    if not db_user.is_verified:
        return {"message": "Email not verified"}

    token = create_access_token({"user_id": db_user.id})

    return {
        "access_token": token,
        "token_type": "bearer"
    }
    
@router.get("/me")
def get_me(current_user: User = Depends(get_current_user)):

    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email
    }    