from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import Date, DateTime, Numeric, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base


class ImportGass(Base):
    __tablename__ = "tb_import_gass"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    ac_date: Mapped[date] = mapped_column(Date, index=True)
    gass_id: Mapped[int] = mapped_column(index=True)
    litter: Mapped[Decimal] = mapped_column(Numeric(14, 2))
    unit_cost: Mapped[Decimal] = mapped_column(Numeric(14, 4))
    create_by: Mapped[int] = mapped_column()
    create_date: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())