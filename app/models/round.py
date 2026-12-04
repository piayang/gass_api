from datetime import date, datetime

from sqlalchemy import Date, DateTime, SmallInteger, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base
from app.models.enums import RecordStatus, RoundStatus, enum_column


class Round(Base):
    __tablename__ = "tb_rounds"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    ac_date: Mapped[date] = mapped_column(Date, index=True)
    rounds: Mapped[int] = mapped_column(SmallInteger)
    round_status: Mapped[RoundStatus] = mapped_column(
        enum_column(RoundStatus), default=RoundStatus.OPEN
    )
    open_userid: Mapped[int] = mapped_column()
    open_datetime: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    close_userid: Mapped[int | None] = mapped_column()
    close_datetime: Mapped[datetime | None] = mapped_column(DateTime)
    sts: Mapped[RecordStatus] = mapped_column(enum_column(RecordStatus), default=RecordStatus.ACTIVE)
    remark: Mapped[str | None] = mapped_column(String(255))