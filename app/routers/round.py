from datetime import date, datetime

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.deps import get_current_user
from app.core.permissions import User_permission, require_perm
from app.db.database import get_db
from app.models import RecordStatus, Round, RoundStatus, User
from app.schemas import RoundClose, RoundOpen, RoundOut

router = APIRouter(prefix="/rounds", tags=["Rounds"])


@router.post("/open", response_model=RoundOut, status_code=status.HTTP_201_CREATED)
def open_round(
    data: RoundOpen,
    db: Session = Depends(get_db),
    user: User = Depends(require_perm(User_permission.ROUND_OPEN)),
):
    # Rule 1: only one open round at a time
    current_open = db.scalar(
        select(Round).where(
            Round.round_status == RoundStatus.OPEN,
            Round.sts == RecordStatus.ACTIVE,
        )
    )
    if current_open:
        raise HTTPException(
            status_code=409,
            detail=f"Round {current_open.rounds} on {current_open.ac_date} is still open. Close it first.",
        )

    # Rule 2: same date + same round can't be opened twice
    existing = db.scalar(
        select(Round).where(
            Round.ac_date == data.ac_date,
            Round.rounds == data.rounds,
            Round.sts == RecordStatus.ACTIVE,
        )
    )
    if existing:
        raise HTTPException(status_code=409, detail="This round was already opened for this date")

    # Rule 3: round 2 needs round 1 of the same date
    if data.rounds == 2:
        round_1 = db.scalar(
            select(Round).where(
                Round.ac_date == data.ac_date,
                Round.rounds == 1,
                Round.sts == RecordStatus.ACTIVE,
            )
        )
        if round_1 is None:
            raise HTTPException(status_code=400, detail="Open and close round 1 first")

    rnd = Round(
        **data.model_dump(),
        open_userid=user.userid,
        round_status=RoundStatus.OPEN,
        sts=RecordStatus.ACTIVE,
    )
    db.add(rnd)
    db.commit()
    db.refresh(rnd)
    return rnd


@router.post("/{round_id}/close", response_model=RoundOut)
def close_round(
    round_id: int,
    data: RoundClose,
    db: Session = Depends(get_db),
    user: User = Depends(require_perm(User_permission.ROUND_CLOSE)),
):
    rnd = db.get(Round, round_id)
    if rnd is None or rnd.sts != RecordStatus.ACTIVE:
        raise HTTPException(status_code=404, detail="Round not found")
    if rnd.round_status == RoundStatus.CLOSE:
        raise HTTPException(status_code=409, detail="Round is already closed")

    rnd.round_status = RoundStatus.CLOSE
    rnd.close_userid = user.userid
    rnd.close_datetime = datetime.now()
    if data.remark:
        rnd.remark = data.remark

    db.commit()
    db.refresh(rnd)
    return rnd


@router.get("/current", response_model=RoundOut | None)
def get_current_round(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return db.scalar(
        select(Round).where(
            Round.round_status == RoundStatus.OPEN,
            Round.sts == RecordStatus.ACTIVE,
        )
    )


@router.get("", response_model=list[RoundOut])
def list_rounds(
    ac_date: date | None = None,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    stmt = select(Round).order_by(Round.ac_date.desc(), Round.rounds)
    if ac_date is not None:
        stmt = stmt.where(Round.ac_date == ac_date)
    return db.scalars(stmt).all()