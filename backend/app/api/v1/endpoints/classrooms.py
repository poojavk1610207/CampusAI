
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.academic import Classroom


router = APIRouter(tags=["Classrooms"])


@router.get("/")
async def get_classrooms(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(
        select(Classroom).where(Classroom.is_active == True)
    )

    classrooms = result.scalars().all()

    return [
        {
            "id": room.id,
            "room_number": room.room_number,
            "building": room.building,
            "capacity": room.capacity,
            "room_type": room.room_type.value,
            "status": room.status.value
        }
        for room in classrooms
    ]


@router.get("/{classroom_id}")
async def get_classroom(
    classroom_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(
        select(Classroom).where(Classroom.id == classroom_id)
    )

    room = result.scalar_one_or_none()

    if not room:
        raise HTTPException(
            status_code=404,
            detail="Classroom not found"
        )

    return {
        "id": room.id,
        "room_number": room.room_number,
        "building": room.building,
        "capacity": room.capacity,
        "room_type": room.room_type.value,
        "status": room.status.value
    }
