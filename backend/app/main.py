from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import Base, engine
from app import models  # noqa: F401 - registers models with SQLAlchemy metadata
from app.routers import auth, admin, dashboard

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name, version="0.2.0",
              description="CampusAI Stage 2 — authentication and role-based foundation")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(admin.router)
app.include_router(dashboard.router)

@app.get("/")
def root():
    return {"app": "CampusAI", "stage": 2, "status": "running", "docs": "/docs"}

@app.get("/health")
def health():
    return {"status": "ok"}
