
import enum

from sqlalchemy import (
    Column, Integer, String, ForeignKey,
    DateTime, Enum, Boolean, Float
)
from sqlalchemy.orm import relationship

from app.core.database import Base


class AttendanceStatus(str, enum.Enum):
    PRESENT = "PRESENT"
    LATE = "LATE"
    ABSENT = "ABSENT"


class StudentFaceTemplate(Base):
    __tablename__ = "student_face_templates"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), unique=True)
    template_data = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)


class StaffFingerprintTemplate(Base):
    __tablename__ = "staff_fingerprint_templates"

    id = Column(Integer, primary_key=True, index=True)
    staff_id = Column(Integer, ForeignKey("staff.id"), unique=True)
    template_data = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)


class StudentAttendance(Base):
    __tablename__ = "student_attendance"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    classroom_id = Column(Integer, ForeignKey("classrooms.id"))

    attendance_date = Column(DateTime, nullable=False)
    check_in_time = Column(DateTime)
    status = Column(
        Enum(AttendanceStatus),
        default=AttendanceStatus.PRESENT
    )
    verification_method = Column(String(30), default="FACE_ID")

    student = relationship("Student")


class StaffAttendance(Base):
    __tablename__ = "staff_attendance"

    id = Column(Integer, primary_key=True, index=True)
    staff_id = Column(Integer, ForeignKey("staff.id"))

    attendance_date = Column(DateTime, nullable=False)
    check_in_time = Column(DateTime)
    status = Column(
        Enum(AttendanceStatus),
        default=AttendanceStatus.PRESENT
    )
    verification_method = Column(String(30), default="FINGERPRINT")

    staff = relationship("Staff")


class LatecomerRecord(Base):
    __tablename__ = "latecomer_records"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    arrival_time = Column(DateTime, nullable=False)
    delay_minutes = Column(Integer, default=0)

    id_card_collected = Column(Boolean, default=False)
    id_card_collected_at = Column(DateTime)
    id_card_returned = Column(Boolean, default=False)
    id_card_returned_at = Column(DateTime)

    student = relationship("Student")
