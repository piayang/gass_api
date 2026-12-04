from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import Date, DateTime, Numeric, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base
from app.models.enums import RecordStatus, enum_column


class GassPriceDaily(Base):
    __tablename__ = "tb_gassprice_daily"

    price_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    ac_date: Mapped[date] = mapped_column(Date, index=True)
    gass_id: Mapped[int] = mapped_column(index=True)
    unit_cost: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    unit_price: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    sts: Mapped[RecordStatus] = mapped_column(enum_column(RecordStatus), default=RecordStatus.ACTIVE)
    create_date: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    create_by: Mapped[int] = mapped_column()
    update_date: Mapped[datetime | None] = mapped_column(DateTime, onupdate=func.now())
    update_by: Mapped[int | None] = mapped_column()