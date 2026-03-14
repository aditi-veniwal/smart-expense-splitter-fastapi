from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.services.settlement_service import min_cash_flow, calculate_balances
from app.models.expense import Expense, ExpenseSplit
from app.database import get_db
from app.schemas.expense_schema import ExpenseCreate
from app.models.expense import Expense, ExpenseSplit
from app.utils.auth_dependency import get_current_user
from app.models.user import User
from app.services.settlement_service import get_balances

router = APIRouter(prefix="/expenses", tags=["Expenses"])


@router.post("/")
def create_expense(
    data: ExpenseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    expense = Expense(
        group_id=data.group_id,
        paid_by=current_user.id,
        amount=data.amount,
        description=data.description,
        split_type="exact"
    )

    db.add(expense)
    db.commit()
    db.refresh(expense)

    for split in data.splits:
        split_row = ExpenseSplit(
            expense_id=expense.id,
            user_id=split.user_id,
            amount=split.amount
        )

        db.add(split_row)

    db.commit()

    return {"message": "Expense added"}

@router.get("/groups/{group_id}/settlements")
def get_settlements(
    group_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    expenses = db.query(Expense).filter(
        Expense.group_id == group_id
    ).all()

    splits = db.query(ExpenseSplit).join(
        Expense, Expense.id == ExpenseSplit.expense_id
    ).filter(
        Expense.group_id == group_id
    ).all()

    balances = calculate_balances(expenses, splits)

    settlements = min_cash_flow(balances)

    return settlements

@router.get("/groups/{group_id}/expenses")
def get_group_expenses(
    group_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    expenses = db.query(Expense).filter(
        Expense.group_id == group_id
    ).all()

    return expenses

@router.put("/{expense_id}")
def update_expense(
    expense_id: int,
    description: str,
    amount: float,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    expense = db.query(Expense).filter(
        Expense.id == expense_id
    ).first()

    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    expense.description = description
    expense.amount = amount

    db.commit()

    return {"message": "Expense updated"}

@router.delete("/{expense_id}")
def delete_expense(
    expense_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    expense = db.query(Expense).filter(
        Expense.id == expense_id
    ).first()

    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    # delete splits first
    db.query(ExpenseSplit).filter(
        ExpenseSplit.expense_id == expense_id
    ).delete()

    # delete expense
    db.delete(expense)
    db.commit()

    return {"message": "Expense deleted"}


@router.get("/groups/{group_id}/balances")
def group_balances(
    group_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    expenses = db.query(Expense).filter(
        Expense.group_id == group_id
    ).all()

    splits = db.query(ExpenseSplit).join(
        Expense, Expense.id == ExpenseSplit.expense_id
    ).filter(
        Expense.group_id == group_id
    ).all()

    balances = get_balances(expenses, splits)

    return balances