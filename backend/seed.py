
import asyncio

from sqlalchemy import select

from app.core.database import AsyncSessionLocal, engine, Base
from app.core.security import hash_password

from app.models import (
    User,
    Department,
    Student,
    Staff,
    Classroom,
    RoomStatus,
    RoomType,
)


async def seed_data():

    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

    async with AsyncSessionLocal() as session:

        # Create department if it does not exist
        result = await session.execute(
            select(Department).where(Department.code == "CSE")
        )
        department = result.scalar_one_or_none()

        if department is None:
            department = Department(
                name="Computer Science and Engineering",
                code="CSE"
            )
            session.add(department)
            await session.flush()

        # Sample user accounts
        users_data = [
            ("superadmin@campusai.edu", "SUPER_ADMIN", "Super Administrator"),
            ("admin@campusai.edu", "CAMPUS_ADMIN", "Campus Administrator"),
            ("hod.cse@campusai.edu", "HOD", "CSE HOD"),
            ("faculty@campusai.edu", "FACULTY_STAFF", "Faculty Member"),
            ("student@campusai.edu", "STUDENT", "Sample Student"),
            ("security@campusai.edu", "SECURITY_PERSONNEL", "Security Officer"),
        ]

        created_users = {}

        for email, role, name in users_data:

            result = await session.execute(
                select(User).where(User.email == email)
            )
            user = result.scalar_one_or_none()

            if user is None:
                user = User(
                    full_name=name,
                    email=email,
                    hashed_password=hash_password("password123"),
                    role=role,
                    is_active=True
                )
                session.add(user)
                await session.flush()

            created_users[role] = user

        # Create student profile
        student_user = created_users["STUDENT"]

        result = await session.execute(
            select(Student).where(
                Student.user_id == student_user.id
            )
        )

        if result.scalar_one_or_none() is None:
            session.add(
                Student(
                    user_id=student_user.id,
                    roll_number="REG2026CSE001",
                    department_id=department.id,
                    year=3,
                    section="A"
                )
            )

        # Create staff profile
        staff_user = created_users["FACULTY_STAFF"]

        result = await session.execute(
            select(Staff).where(
                Staff.user_id == staff_user.id
            )
        )

        if result.scalar_one_or_none() is None:
            session.add(
                Staff(
                    user_id=staff_user.id,
                    employee_id="FAC202601",
                    department_id=department.id,
                    designation="Assistant Professor"
                )
            )

        # Create sample classrooms
        rooms = [
            ("LH-101", "Science Block", 60, RoomType.CLASSROOM, RoomStatus.AVAILABLE),
            ("CS-LAB-01", "Technology Block", 35, RoomType.LABORATORY, RoomStatus.OCCUPIED),
            ("AUD-01", "Main Block", 250, RoomType.SEMINAR_HALL, RoomStatus.AVAILABLE),
        ]

        for number, building, capacity, room_type, status in rooms:

            result = await session.execute(
                select(Classroom).where(
                    Classroom.room_number == number
                )
            )

            if result.scalar_one_or_none() is None:
                session.add(
                    Classroom(
                        room_number=number,
                        building=building,
                        capacity=capacity,
                        room_type=room_type,
                        status=status
                    )
                )

        await session.commit()

        print("CampusAI sample database created successfully!")


if __name__ == "__main__":
    asyncio.run(seed_data())
