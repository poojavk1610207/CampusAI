
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.api.deps import require_role
from app.models.user import User
from app.models.attendance import LatecomerRecord


router = APIRouter(tags=["Latecomers"])


@router.get("/active")
async def get_active_latecomers(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(
        require_role(
            "SUPER_ADMIN",
            "CAMPUS_ADMIN",
            "SECURITY_PERSONNEL"
        )
    )
):
    result = await db.execute(
        select(LatecomerRecord)
        .where(LatecomerRecord.id_card_returned == False)
        .order_by(LatecomerRecord.arrival_time.desc())
    )

    records = result.scalars().all()

    return [
        {
            "id": record.id,
            "student_id": record.student_id,
            "arrival_time": record.arrival_time.isoformat(),
            "delay_minutes": record.delay_minutes,
            "id_card_collected": record.id_card_collected,
            "id_card_returned": record.id_card_returned
        }
        for record in records
    ]


@router.post("/{record_id}/collect-id")
async def collect_id_card(
    record_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(
        require_role("SECURITY_PERSONNEL", "SUPER_ADMIN")
    )
):
    result = await db.execute(
        select(LatecomerRecord).where(
            LatecomerRecord.id == record_id
        )
    )

    record = result.scalar_one_or_none()

    if not record:
        raise HTTPException(
            status_code=404,
            detail="Latecomer record not found"
        )

    if record.id_card_collected:
        raise HTTPException(
            status_code=400,
            detail="ID card has already been collected"
        )

    record.id_card_collected = True

    await db.commit()

    return {"message": "Student ID card collected successfully"}


@router.post("/{record_id}/return-id")
async def return_id_card(
    record_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(
        require_role("SECURITY_PERSONNEL", "SUPER_ADMIN")
    )
):
    result = await db.execute(
        select(LatecomerRecord).where(
            LatecomerRecord.id == record_id
        )
    )

    record = result.scalar_one_or_none()

    if not record:
        raise HTTPException(
            status_code=404,
            detail="Latecomer record not found"
        )

    if not record.id_card_collected:
        raise HTTPException(
            status_code=400,
            detail="ID card has not been collected"
        )

    if record.id_card_returned:
        raise HTTPException(
            status_code=400,
            detail="ID card has already been returned"
        )

    record.id_card_returned = True

    await db.commit()

    return {"message": "Student ID card returned successfully"}
