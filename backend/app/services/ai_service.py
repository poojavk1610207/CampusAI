
import google.generativeai as genai

from datetime import date

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.models.user import User, Student, Staff
from app.models.attendance import LatecomerRecord
from app.models.academic import Classroom, RoomStatus


if settings.GEMINI_API_KEY:
    genai.configure(api_key=settings.GEMINI_API_KEY)


class AIAttendanceAgent:

    @staticmethod
    async def gather_campus_metrics(
        db: AsyncSession,
        current_user: User
    ) -> dict:

        total_students = (
            await db.execute(
                select(func.count(Student.id))
            )
        ).scalar() or 0

        total_staff = (
            await db.execute(
                select(func.count(Staff.id))
            )
        ).scalar() or 0

        today_late = (
            await db.execute(
                select(func.count(LatecomerRecord.id))
                .where(
                    func.date(LatecomerRecord.arrival_time)
                    == date.today().isoformat()
                )
            )
        ).scalar() or 0

        total_rooms = (
            await db.execute(
                select(func.count(Classroom.id))
            )
        ).scalar() or 0

        available_rooms = (
            await db.execute(
                select(func.count(Classroom.id))
                .where(Classroom.status == RoomStatus.AVAILABLE)
            )
        ).scalar() or 0

        return {
            "total_students": total_students,
            "total_staff": total_staff,
            "today_latecomers": today_late,
            "total_classrooms": total_rooms,
            "available_classrooms": available_rooms,
            "user_role": current_user.role,
            "user_name": current_user.full_name
        }

    @classmethod
    async def answer_query(
        cls,
        question: str,
        current_user: User,
        db: AsyncSession
    ) -> str:

        metrics = await cls.gather_campus_metrics(
            db,
            current_user
        )

        admin_roles = [
            "SUPER_ADMIN",
            "CAMPUS_ADMIN",
            "HOD"
        ]

        if current_user.role not in admin_roles:
            return (
                "The campus-wide AI analytics assistant "
                "is currently available only to authorized "
                "administrators. Please use your personal "
                "dashboard for your own records."
            )

        system_prompt = f"""
You are CampusAI, an intelligent college management assistant.

Logged-in administrator: {current_user.full_name}
Role: {current_user.role}

Campus information:
- Total students: {metrics['total_students']}
- Total staff: {metrics['total_staff']}
- Today's latecomers: {metrics['today_latecomers']}
- Total classrooms: {metrics['total_classrooms']}
- Available classrooms: {metrics['available_classrooms']}

Rules:
1. Answer using the campus information provided.
2. Be professional and clear.
3. Do not invent attendance records or statistics.
4. Do not make disciplinary decisions.
5. If information is unavailable, say so.
"""

        if not settings.GEMINI_API_KEY:
            return (
                "CampusAI Agent: "
                f"There are {metrics['total_students']} students, "
                f"{metrics['total_staff']} staff members, "
                f"{metrics['today_latecomers']} latecomers today, "
                f"and {metrics['available_classrooms']} available "
                f"classrooms out of {metrics['total_classrooms']}."
            )

        try:
            model = genai.GenerativeModel("gemini-1.5-flash")

            response = model.generate_content(
                f"{system_prompt}\nUser question: {question}"
            )

            return response.text.strip()

        except Exception:
            return (
                "The AI service is temporarily unavailable. "
                "Please try again later."
            )
