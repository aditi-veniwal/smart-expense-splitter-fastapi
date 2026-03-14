from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import expense
from app.models.comment import Comment
from app.models.user import User
from app.schemas.comment_schema import CommentCreate, CommentUpdate
from app.utils.auth_dependency import get_current_user
from app.models.expense import Expense

router = APIRouter(prefix="/comments", tags=["Comments"])

@router.post("/expenses/{expense_id}/comments")
def add_comment(
    expense_id: int,
    data: CommentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    expense = db.query(Expense).filter(Expense.id == expense_id).first()

    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    
    comment = Comment(
        expense_id=expense_id,
        user_id=current_user.id,
        content=data.content,
        parent_comment_id=data.parent_comment_id
    )

    db.add(comment)
    db.commit()
    db.refresh(comment)

    return comment

@router.get("/expenses/{expense_id}/comments")
def get_comments(
    expense_id: int,
    db: Session = Depends(get_db)
):

    comments = db.query(Comment).filter(
        Comment.expense_id == expense_id
    ).all()

    return comments



@router.put("/{comment_id}")
def update_comment(
    comment_id: int,
    data: CommentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    comment = db.query(Comment).filter(
        Comment.id == comment_id
    ).first()

    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")

    if comment.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed")

    comment.content = data.content

    db.commit()

    return {"message": "Comment updated"}

@router.delete("/{comment_id}")
def delete_comment(
    comment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    comment = db.query(Comment).filter(
        Comment.id == comment_id
    ).first()

    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")

    if comment.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed")

    db.delete(comment)
    db.commit()

    return {"message": "Comment deleted"}

