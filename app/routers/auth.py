from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.deps import get_current_user
from app.core.security import create_access_token, verify_password
from app.db.database import get_db
from app.models import User, UserStatus
from app.schemas import Token, UserMe

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/login", response_model=Token)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.user_name == form.username))

    if (
        user is None
        or user.sts != UserStatus.ACTIVE
        or not verify_password(form.password, user.user_password)
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = create_access_token(user.userid, user.user_role.value)
    return Token(access_token=token)


@router.get("/me", response_model=UserMe)
def read_me(user: User = Depends(get_current_user)):
    return user