import datetime as dt
from decimal import Decimal

from sqlalchemy import Date, DateTime, Numeric, String, func, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base
from app.models.enums import RecordStatus, enum_column


class ExchangeRate(Base):
    __tablename__ = "tb_exchange_rate"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    ac_date: Mapped[dt.date] = mapped_column(Date, index=True)
    currency: Mapped[str] = mapped_column(String(3))
    buy: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    sell: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    userid: Mapped[int] = mapped_column()
    sts: Mapped[RecordStatus] = mapped_column(enum_column(RecordStatus), default=RecordStatus.ACTIVE)
    datetime: Mapped[dt.datetime] = mapped_column(DateTime, server_default=func.now())