from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import Date, DateTime, Numeric, SmallInteger, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base
from app.models.enums import ApproveStatus, enum_column


class StockinTank(Base):
    __tablename__ = "tb_stockin_tank"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    ac_date: Mapped[date] = mapped_column(Date, index=True)
    tank_id: Mapped[int] = mapped_column(index=True)
    round: Mapped[int] = mapped_column(SmallInteger)

    height_before: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    litter_before: Mapped[Decimal] = mapped_column(Numeric(14, 2))
    height_after: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    litter_after: Mapped[Decimal] = mapped_column(Numeric(14, 2))
    stockin_litter: Mapped[Decimal] = mapped_column(Numeric(14, 2))

    last_unitcost: Mapped[Decimal] = mapped_column(Numeric(14, 4))
    stockin_unitcost: Mapped[Decimal] = mapped_column(Numeric(14, 4))
    current_unitcost: Mapped[Decimal] = mapped_column(Numeric(14, 4))

    status: Mapped[ApproveStatus] = mapped_column(
        enum_column(ApproveStatus), default=ApproveStatus.OPEN
    )
    create_by: Mapped[int] = mapped_column()
    create_date: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    approve_by: Mapped[int | None] = mapped_column()
    approve_date: Mapped[datetime | None] = mapped_column(DateTime)
    canceled_by: Mapped[int | None] = mapped_column()
    canceled_date: Mapped[datetime | None] = mapped_column(DateTime)
    cancel_remark: Mapped[str | None] = mapped_column(String(255))