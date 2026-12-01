
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.database import engine, Base, get_db
from app.api.v1.api import api_router
from app.api.deps import get_current_user
from app.services.ai_service import AIAttendanceAgent

# Import models so SQLAlchemy registers all database tables
from app import models


app = FastAPI(
    title=settings.PROJECT_NAME,
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Connect all API endpoints
app.include_router(
    api_router,
    prefix=settings.API_V1_STR
)


@app.get("/")
async def home():
    return {
        "message": "Welcome to CampusAI Backend",
        "status": "Running"
    }


@app.post(
    f"{settings.API_V1_STR}/ai/ask",
    tags=["AI Campus Agent"]
)
async def ask_ai_agent(
    question: str,
    current_user=Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    response = await AIAttendanceAgent.answer_query(
        question,
        current_user,
        db
    )

    return {"answer": response}


@app.on_event("startup")
async def on_startup():
    async with engine.begin() as connection:
        await connection.run_sync(
            Base.metadata.create_all
        )
