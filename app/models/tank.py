from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base
from app.models.enums import UseStatus, enum_column


class Tank(Base):
    __tablename__ = "tb_tanks"

    tank_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    tank_code: Mapped[str] = mapped_column(String(20), unique=True)
    tank_name: Mapped[str] = mapped_column(String(100))
    gass_id: Mapped[int] = mapped_column(index=True)
    size_d: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    size_l: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    create_by: Mapped[int] = mapped_column()
    create_date: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    status: Mapped[UseStatus] = mapped_column(enum_column(UseStatus), default=UseStatus.USE)