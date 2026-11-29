from sqlalchemy import select
from app.database import Base, engine, SessionLocal
from app.models import Department, User
from app.security import hash_password

Base.metadata.create_all(bind=engine)

DEPARTMENTS = [
    ("Computer Science and Engineering", "CSE"),
    ("Information Technology", "IT"),
    ("Electronics and Communication", "ECE"),
    ("Mechanical Engineering", "MECH"),
]
DEMO_USERS = [
    ("CampusAI Super Admin", "admin@campusai.local", "SUPER_ADMIN", None, None, None),
    ("Campus Administrator", "campusadmin@campusai.local", "CAMPUS_ADMIN", None, None, None),
    ("Department HOD", "hod@campusai.local", "HOD", "CSE", None, "Head of Department"),
    ("Faculty Member", "faculty@campusai.local", "FACULTY_STAFF", "CSE", None, "Assistant Professor"),
    ("Demo Student", "student@campusai.local", "STUDENT", "CSE", "CSE2026001", None),
    ("Security Officer", "security@campusai.local", "SECURITY", None, None, None),
]

with SessionLocal() as db:
    department_map = {}
    for name, code in DEPARTMENTS:
        department = db.scalar(select(Department).where(Department.code == code))
        if department is None:
            department = Department(name=name, code=code)
            db.add(department)
            db.flush()
        department_map[code] = department.id

    for name, email, role, dept_code, reg_no, designation in DEMO_USERS:
        existing = db.scalar(select(User).where(User.email == email))
        if existing is None:
            db.add(User(
                full_name=name, email=email, password_hash=hash_password("Campus@123"),
                role=role, department_id=department_map.get(dept_code),
                register_number=reg_no, designation=designation, is_active=True,
            ))
    db.commit()

print("CampusAI Stage 2 demo data is ready.")
print("Demo password for all six accounts: Campus@123")
