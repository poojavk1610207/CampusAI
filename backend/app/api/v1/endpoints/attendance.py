
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.user import User, Student, Staff
from app.models.attendance import StudentAttendance, StaffAttendance


router = APIRouter(tags=["Attendance"])


@router.get("/student/me")
async def get_student_attendance(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(
        select(Student).where(Student.user_id == current_user.id)
    )
    student = result.scalar_one_or_none()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student profile not found"
        )

    result = await db.execute(
        select(StudentAttendance)
        .where(StudentAttendance.student_id == student.id)
        .order_by(StudentAttendance.attendance_date.desc())
    )

    records = result.scalars().all()

    return [
        {
            "date": record.attendance_date.isoformat(),
            "check_in_time": (
                record.check_in_time.isoformat()
                if record.check_in_time else None
            ),
            "status": record.status.value,
            "verification_method": record.verification_method
        }
        for record in records
    ]


@router.get("/staff/me")
async def get_staff_attendance(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(
        select(Staff).where(Staff.user_id == current_user.id)
    )
    staff = result.scalar_one_or_none()

    if not staff:
        raise HTTPException(
            status_code=404,
            detail="Staff profile not found"
        )

    result = await db.execute(
        select(StaffAttendance)
        .where(StaffAttendance.staff_id == staff.id)
        .order_by(StaffAttendance.attendance_date.desc())
    )

    records = result.scalars().all()

    return [
        {
            "date": record.attendance_date.isoformat(),
            "check_in_time": (
                record.check_in_time.isoformat()
                if record.check_in_time else None
            ),
            "status": record.status.value,
            "verification_method": record.verification_method
        }
        for record in records
    ]
