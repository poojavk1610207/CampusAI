from datetime import date
from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies import get_current_user
from app.models import Department, User

router = APIRouter(prefix="/api/dashboard", tags=["Dashboard"])

@router.get("/summary")
def summary(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    if user.role in {"SUPER_ADMIN", "CAMPUS_ADMIN"}:
        total_users = db.scalar(select(func.count(User.id))) or 0
        active_users = db.scalar(select(func.count(User.id)).where(User.is_active.is_(True))) or 0
        departments = db.scalar(select(func.count(Department.id))) or 0
        role_counts = dict(db.execute(
            select(User.role, func.count(User.id)).group_by(User.role)
        ).all())
        return {
            "scope": "campus",
            "welcome": user.full_name,
            "role": user.role,
            "total_users": total_users,
            "active_users": active_users,
            "departments": departments,
            "users_by_role": role_counts,
            "modules": ["Classroom Information", "IntelliStaff", "SmartClass AI", "Latecomer Management"],
            "message": "Stage 2 is connected. Module workflows will be added in the following stages."
        }
    if user.role == "HOD":
        count_query = select(func.count(User.id)).where(User.department_id == user.department_id)
        department_users = db.scalar(count_query) or 0
        return {"scope": "department", "welcome": user.full_name, "role": user.role,
                "department_id": user.department_id, "department_users": department_users,
                "modules": ["Classroom Information", "IntelliStaff", "SmartClass AI", "Latecomer Management"]}
    return {"scope": "personal", "welcome": user.full_name, "role": user.role,
            "department_id": user.department_id,
            "modules": ["Classroom Information", "IntelliStaff", "SmartClass AI", "Latecomer Management"],
            "message": "Your dashboard will show records permitted for your role as each module is connected."}
