from datetime import date

from sqlalchemy import Date, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base
from app.models.enums import UserStatus, enum_column, UserRole


class User(Base):
    __tablename__ = "tb_user"

    userid: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_name: Mapped[str] = mapped_column(String(50), unique=True)
    user_password: Mapped[str] = mapped_column(String(255))
    user_fullname: Mapped[str] = mapped_column(String(150))
    user_role: Mapped[UserRole] = mapped_column(enum_column(UserRole), default=UserRole.STAFF)
    user_idno: Mapped[str | None] = mapped_column(String(30))
    phone: Mapped[str | None] = mapped_column(String(20))
    sts: Mapped[UserStatus] = mapped_column(enum_column(UserStatus), default=UserStatus.ACTIVE)
    remark: Mapped[str | None] = mapped_column(String(255))
    register_date: Mapped[date] = mapped_column(Date)
    resigned_date: Mapped[date | None] = mapped_column(Date)