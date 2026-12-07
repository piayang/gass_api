from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import RecordStatus, RoundStatus


class RoundOpen(BaseModel):
    ac_date: date
    rounds: int = Field(..., ge=1, le=2)
    open_userid: int = Field(..., gt=0)
    remark: str | None = Field(None, max_length=255)


class RoundClose(BaseModel):
    close_userid: int = Field(..., gt=0)
    remark: str | None = Field(None, max_length=255)


class RoundOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    ac_date: date
    rounds: int
    round_status: RoundStatus
    open_userid: int
    open_datetime: datetime
    close_userid: int | None
    close_datetime: datetime | None
    sts: RecordStatus
    remark: str | None