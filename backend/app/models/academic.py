
import enum

from sqlalchemy import (
    Column, Integer, String, Boolean, ForeignKey,
    Enum, DateTime
)
from sqlalchemy.orm import relationship

from app.core.database import Base


class RoomStatus(str, enum.Enum):
    AVAILABLE = "AVAILABLE"
    OCCUPIED = "OCCUPIED"
    MAINTENANCE = "MAINTENANCE"


class RoomType(str, enum.Enum):
    CLASSROOM = "CLASSROOM"
    LABORATORY = "LABORATORY"
    SEMINAR_HALL = "SEMINAR_HALL"


class Classroom(Base):
    __tablename__ = "classrooms"

    id = Column(Integer, primary_key=True, index=True)
    room_number = Column(String(30), unique=True, nullable=False)
    building = Column(String(100))
    capacity = Column(Integer, nullable=False)
    room_type = Column(Enum(RoomType), default=RoomType.CLASSROOM)
    status = Column(Enum(RoomStatus), default=RoomStatus.AVAILABLE)
    is_active = Column(Boolean, default=True)


class Timetable(Base):
    __tablename__ = "timetables"

    id = Column(Integer, primary_key=True, index=True)
    department_id = Column(Integer, ForeignKey("departments.id"))
    staff_id = Column(Integer, ForeignKey("staff.id"))
    classroom_id = Column(Integer, ForeignKey("classrooms.id"))

    subject = Column(String(100), nullable=False)
    day_of_week = Column(String(20), nullable=False)
    start_time = Column(String(10), nullable=False)
    end_time = Column(String(10), nullable=False)


class ClassroomBooking(Base):
    __tablename__ = "classroom_bookings"

    id = Column(Integer, primary_key=True, index=True)
    classroom_id = Column(Integer, ForeignKey("classrooms.id"))
    booked_by = Column(Integer, ForeignKey("users.id"))

    purpose = Column(String(200))
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)
    is_approved = Column(Boolean, default=False)

    classroom = relationship("Classroom")
