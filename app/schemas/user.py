from datetime import date

from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import UserRole, UserStatus


class UserCreate(BaseModel):
    user_name: str = Field(..., min_length=3, max_length=50, pattern=r"^[a-zA-Z0-9_.]+$")
    password: str = Field(..., min_length=8, max_length=128)
    user_fullname: str = Field(..., max_length=150)
    user_role: UserRole = UserRole.STAFF
    user_idno: str | None = Field(None, max_length=30)
    phone: str | None = Field(None, max_length=20)
    remark: str | None = Field(None, max_length=255)
    register_date: date | None = None


class UserUpdate(BaseModel):
    user_fullname: str | None = Field(None, max_length=150)
    user_role: UserRole | None = None
    user_idno: str | None = Field(None, max_length=30)
    phone: str | None = Field(None, max_length=20)
    remark: str | None = Field(None, max_length=255)


class PasswordReset(BaseModel):
    new_password: str = Field(..., min_length=8, max_length=128)


class PasswordChange(BaseModel):
    old_password: str
    new_password: str = Field(..., min_length=8, max_length=128)


class UserResign(BaseModel):
    resigned_date: date | None = None
    remark: str | None = Field(None, max_length=255)


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    userid: int
    user_name: str
    user_fullname: str
    user_role: UserRole
    user_idno: str | None
    phone: str | None
    sts: UserStatus
    remark: str | None
    register_date: date
    resigned_date: date | None