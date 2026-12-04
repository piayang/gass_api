from datetime import datetime

from sqlalchemy import DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base
from app.models.enums import UseStatus, enum_column


class Case(Base):
    __tablename__ = "tb_cases"

    cases_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    case_code: Mapped[str] = mapped_column(String(20), unique=True)
    case_name: Mapped[str] = mapped_column(String(100))
    create_by: Mapped[int] = mapped_column()
    create_date: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    status: Mapped[UseStatus] = mapped_column(enum_column(UseStatus), default=UseStatus.USE)