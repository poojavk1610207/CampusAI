# Stage 2 API smoke tests

Run the backend, then use http://127.0.0.1:8000/docs.

1. `GET /health` should return `{"status":"ok"}`.
2. `POST /api/auth/login` with `admin@campusai.local` / `Campus@123` returns an access token.
3. Click Authorize in Swagger and enter `Bearer <access_token>`.
4. `GET /api/auth/me` returns the signed-in Super Admin.
5. `GET /api/dashboard/summary` returns campus totals and user counts by role.
6. `GET /api/admin/users` returns the seeded demo users.
7. `GET /api/admin/departments` returns the four seeded departments.
8. Sign in as `student@campusai.local`; `GET /api/admin/users` must return HTTP 403.
9. Try an incorrect password; login must return HTTP 401.

The API does not expose password hashes in response schemas.
