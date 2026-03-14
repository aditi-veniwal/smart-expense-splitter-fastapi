from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.group import Group, GroupMember
from app.schemas.group_schema import GroupCreate, AddMember
from app.utils.auth_dependency import get_current_user
from app.models.user import User

router = APIRouter(prefix="/groups", tags=["Groups"])


@router.post("/")
def create_group(
    group: GroupCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    new_group = Group(
        name=group.name,
        created_by=current_user.id
    )

    db.add(new_group)
    db.commit()
    db.refresh(new_group)

    member = GroupMember(
        group_id=new_group.id,
        user_id=current_user.id,
        role="admin"
    )

    db.add(member)
    db.commit()

    return new_group

@router.get("/")
def get_groups(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    groups = db.query(GroupMember).filter(
        GroupMember.user_id == current_user.id
    ).all()

    return groups

@router.get("/{group_id}")
def get_group(
    group_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    group = db.query(Group).filter(Group.id == group_id).first()

    if not group:
        raise HTTPException(status_code=404, detail="Group not found")

    return group

@router.post("/{group_id}/members")
def add_member(
    group_id: int,
    member: AddMember,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    group = db.query(Group).filter(Group.id == group_id).first()

    if not group:
        raise HTTPException(status_code=404, detail="Group not found")

    new_member = GroupMember(
        group_id=group_id,
        user_id=member.user_id
    )

    db.add(new_member)
    db.commit()

    return {"message": "Member added"}