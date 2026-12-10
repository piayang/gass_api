from datetime import date

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.permissions import User_permission, require_perm
from app.core.security import hash_password
from app.db.database import get_db
from app.models import User, UserStatus
from app.schemas import PasswordReset, UserCreate, UserOut, UserResign, UserUpdate

router = APIRouter(prefix="/users", tags=["Users"])


def get_user_or_404(db: Session, userid: int) -> User:
    user = db.get(User, userid)
    if user is None:
        raise HTTPException(status_code=404, detail=f"User {userid} not found")
    return user


@router.post("", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user(
    data: UserCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_perm(User_permission.USER_MANAGE)),
):
    exists = db.scalar(select(User).where(User.user_name == data.user_name))
    if exists:
        raise HTTPException(status_code=409, detail=f"User name '{data.user_name}' already exists")

    user = User(
        user_name=data.user_name,
        user_password=hash_password(data.password),
        user_fullname=data.user_fullname,
        user_role=data.user_role,
        user_idno=data.user_idno,
        phone=data.phone,
        remark=data.remark,
        register_date=data.register_date or date.today(),
        sts=UserStatus.ACTIVE,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.get("", response_model=list[UserOut])
def list_users(
    sts: UserStatus | None = None,
    db: Session = Depends(get_db),
    admin: User = Depends(require_perm(User_permission.USER_MANAGE)),
):
    stmt = select(User).order_by(User.userid)
    if sts is not None:
        stmt = stmt.where(User.sts == sts)
    return db.scalars(stmt).all()


@router.get("/{userid}", response_model=UserOut)
def get_user(
    userid: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_perm(User_permission.USER_MANAGE)),
):
    return get_user_or_404(db, userid)


@router.patch("/{userid}", response_model=UserOut)
def update_user(
    userid: int,
    data: UserUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_perm(User_permission.USER_MANAGE)),
):
    user = get_user_or_404(db, userid)
    changes = data.model_dump(exclude_unset=True, exclude_none=True)

    if (
        "user_role" in changes
        and user.userid == admin.userid
        and changes["user_role"] != user.user_role
    ):
        raise HTTPException(status_code=400, detail="You cannot change your own role")

    for field, value in changes.items():
        setattr(user, field, value)

    db.commit()
    db.refresh(user)
    return user


@router.post("/{userid}/reset-password")
def reset_password(
    userid: int,
    data: PasswordReset,
    db: Session = Depends(get_db),
    admin: User = Depends(require_perm(User_permission.USER_MANAGE)),
):
    user = get_user_or_404(db, userid)
    user.user_password = hash_password(data.new_password)
    db.commit()
    return {"message": f"Password reset for '{user.user_name}'"}


@router.post("/{userid}/resign", response_model=UserOut)
def resign_user(
    userid: int,
    data: UserResign,
    db: Session = Depends(get_db),
    admin: User = Depends(require_perm(User_permission.USER_MANAGE)),
):
    user = get_user_or_404(db, userid)

    if user.userid == admin.userid:
        raise HTTPException(status_code=400, detail="You cannot resign yourself")
    if user.sts == UserStatus.RESIGNED:
        raise HTTPException(status_code=409, detail="User is already resigned")

    user.sts = UserStatus.RESIGNED
    user.resigned_date = data.resigned_date or date.today()
    if data.remark:
        user.remark = data.remark

    db.commit()
    db.refresh(user)
    return user