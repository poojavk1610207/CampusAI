
from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

VALID_ROLES = {
    "SUPER_ADMIN",
    "CAMPUS_ADMIN",
    "HOD",
    "FACULTY_STAFF",
    "STUDENT",
    "SECURITY",
}

# Accept normal email addresses and development addresses such as
# admin@campusai.local
EmailAddress = Annotated[
    str,
    Field(
        min_length=5,
        max_length=254,
        pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
    )
]


class LoginRequest(BaseModel):
    email: EmailAddress
    password: str = Field(min_length=1, max_length=128)


class UserPublic(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    full_name: str
    email: str
    role: str
    department_id: int | None
    register_number: str | None
    staff_id: str | None
    designation: str | None
    is_active: bool
    created_at: datetime


class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserPublic


class UserCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=160)
    email: EmailAddress
    password: str = Field(min_length=8, max_length=128)
    role: str
    department_id: int | None = None
    register_number: str | None = None
    staff_id: str | None = None
    designation: str | None = None


class DepartmentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    code: str = Field(min_length=2, max_length=20)
    description: str | None = None


class DepartmentPublic(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    code: str
    description: str | None
    created_at: datetime

