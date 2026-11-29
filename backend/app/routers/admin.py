from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies import get_current_user, require_roles
from app.models import Department, User
from app.schemas import DepartmentCreate, DepartmentPublic, UserCreate, UserPublic, VALID_ROLES
from app.security import hash_password

router = APIRouter(prefix="/api/admin", tags=["Administration"])

@router.get("/departments", response_model=list[DepartmentPublic])
def list_departments(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return list(db.scalars(select(Department).order_by(Department.name)).all())

@router.post("/departments", response_model=DepartmentPublic, status_code=201)
def create_department(payload: DepartmentCreate, db: Session = Depends(get_db),
                      admin: User = Depends(require_roles("SUPER_ADMIN", "CAMPUS_ADMIN"))):
    exists = db.scalar(select(Department).where(
        (Department.name == payload.name) | (Department.code == payload.code.upper())
    ))
    if exists:
        raise HTTPException(status_code=409, detail="Department name or code already exists.")
    department = Department(name=payload.name.strip(), code=payload.code.strip().upper(),
                             description=payload.description)
    db.add(department)
    db.commit()
    db.refresh(department)
    return department

@router.get("/users", response_model=list[UserPublic])
def list_users(db: Session = Depends(get_db),
               admin: User = Depends(require_roles("SUPER_ADMIN", "CAMPUS_ADMIN"))):
    return list(db.scalars(select(User).order_by(User.full_name)).all())

@router.post("/users", response_model=UserPublic, status_code=201)
def create_user(payload: UserCreate, db: Session = Depends(get_db),
                admin: User = Depends(require_roles("SUPER_ADMIN", "CAMPUS_ADMIN"))):
    if payload.role not in VALID_ROLES:
        raise HTTPException(status_code=422, detail=f"Role must be one of: {', '.join(sorted(VALID_ROLES))}")
    if db.scalar(select(User).where(User.email == payload.email.lower())):
        raise HTTPException(status_code=409, detail="An account with this email already exists.")
    if payload.department_id is not None and db.get(Department, payload.department_id) is None:
        raise HTTPException(status_code=404, detail="Department not found.")
    user = User(
        full_name=payload.full_name.strip(), email=payload.email.lower(),
        password_hash=hash_password(payload.password), role=payload.role,
        department_id=payload.department_id, register_number=payload.register_number,
        staff_id=payload.staff_id, designation=payload.designation,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@router.patch("/users/{user_id}/status", response_model=UserPublic)
def set_user_status(user_id: int, active: bool, db: Session = Depends(get_db),
                    admin: User = Depends(require_roles("SUPER_ADMIN", "CAMPUS_ADMIN"))):
    target = db.get(User, user_id)
    if target is None:
        raise HTTPException(status_code=404, detail="User not found.")
    if target.id == admin.id and not active:
        raise HTTPException(status_code=400, detail="You cannot deactivate your own account.")
    target.is_active = active
    db.commit()
    db.refresh(target)
    return target
