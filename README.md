# CampusAI — Stage 2: Authentication and Role-Based Access

This is the runnable Stage 2 foundation for the CampusAI hackathon project.

## Included
- FastAPI backend with JWT authentication
- Six roles: Super Admin, Campus Administrator, HOD, Faculty/Staff, Student, Security Personnel
- Argon2 password hashing
- SQLAlchemy database models for users and departments
- SQLite default database; MySQL supported through `DATABASE_URL`
- Role-protected user and department administration APIs
- Role-aware dashboard summary API
- React + Vite login and dashboard frontend
- Demo seed data

> Stage 2 is a working foundation. Classroom booking, biometric attendance, latecomer workflows, AI chat, notifications and PDF/Excel reports are later stages and are not claimed to be implemented here. Biometric functions must use consent-based enrollment and compatible hardware; this stage does not collect biometric data.

## Requirements
- Windows 10/11
- Python 3.13 (the `py -3.13` launcher worked in the earlier setup)
- Node.js 20 or newer

## 1. Start the backend (Windows CMD)

Open CMD in the `backend` folder:

```bat
py -3.13 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
copy .env.example .env
python seed.py
python -m uvicorn app.main:app --reload
```

Backend: http://127.0.0.1:8000  
API documentation: http://127.0.0.1:8000/docs  
Health check: http://127.0.0.1:8000/health

If you already created `.venv`, activate it instead of recreating it.

## 2. Start the frontend

Open a second CMD window in the `frontend` folder:

```bat
npm install
npm run dev
```

Open the local URL printed by Vite (usually http://localhost:5173).

## Demo accounts

All demo accounts use password: `Campus@123`

| Role | Email |
|---|---|
| Super Admin | admin@campusai.local |
| Campus Administrator | campusadmin@campusai.local |
| HOD | hod@campusai.local |
| Faculty / Staff | faculty@campusai.local |
| Student | student@campusai.local |
| Security Personnel | security@campusai.local |

Change demo passwords and the JWT secret before any real deployment.

## MySQL (optional)
Create a MySQL database named `campusai`, then edit `backend/.env`:

```env
DATABASE_URL=mysql+pymysql://campusai_user:YOUR_PASSWORD@localhost:3306/campusai
```

Install the requirements again if needed. The included SQLAlchemy models create the Stage 2 tables automatically. For a production deployment, use Alembic migrations rather than `create_all`.

## Useful API routes
- `POST /api/auth/login` — JSON `{ "email": "...", "password": "..." }`
- `GET /api/auth/me` — current signed-in user (Bearer token)
- `GET /api/dashboard/summary` — role-aware summary
- `GET /api/admin/users` — Super Admin / Campus Administrator
- `POST /api/admin/users` — Super Admin / Campus Administrator
- `GET /api/admin/departments` — authenticated users
- `POST /api/admin/departments` — Super Admin / Campus Administrator

## Troubleshooting
- If `python` points to a broken installation, use the active venv's `python` or `py -3.13`.
- If `uvicorn` is not recognized, run it as `python -m uvicorn app.main:app --reload`.
- If port 8000 is busy, stop the other server or run `python -m uvicorn app.main:app --reload --port 8001` and update `VITE_API_URL` in `frontend/.env`.
- Keep the backend terminal open while using the frontend.
