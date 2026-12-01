
from fastapi import APIRouter

from app.api.v1.endpoints import (
    auth,
    attendance,
    classrooms,
    latecomers,
)

api_router = APIRouter()

api_router.include_router(auth.router)
api_router.include_router(
    attendance.router,
    prefix="/attendance"
)
api_router.include_router(
    classrooms.router,
    prefix="/classrooms"
)
api_router.include_router(
    latecomers.router,
    prefix="/latecomers"
)
