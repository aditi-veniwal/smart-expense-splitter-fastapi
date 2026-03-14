from fastapi import FastAPI
from app.database import engine
from app.database import Base
from app.routers import auth
from app.models import user, group, expense, comment, otp
from app.routers import groups
from app.routers import expenses
from app.routers import comments


app = FastAPI(
    title= "Smart Expense Splitter API",
    description= "An API to split expenses among friends and manage shared costs.",
    version= "1.0.0",
)

app.include_router(expenses.router)
app.include_router(auth.router)
app.include_router(groups.router)
app.include_router(comments.router)
Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Smart Expense Splitter API running"}

@app.get("/test")
def test():
    return {"status": "API working"}