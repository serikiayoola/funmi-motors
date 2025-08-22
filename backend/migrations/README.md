# Alembic Migrations

This directory bootstraps Alembic for the WorkshopBooker backend.

- Configure your SQLAlchemy Base import in `backend/migrations/env.py` (see try/except).
- Set `DATABASE_URL` for CI/dev (e.g. `sqlite:///./dev.db` or `postgresql+psycopg2://user:pass@localhost:5432/workshopbooker`).
- Create new migrations:
    alembic revision -m "add bookings table" --autogenerate
- Apply migrations:
    alembic upgrade head
- Check current head(s):
    alembic heads
