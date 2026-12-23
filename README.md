# 20-Day Python + FastAPI Learning Plan

This repository contains my exercises, design notes, SQL practice, and final Student Management REST API built following the 20-Day Python + FastAPI Learning Plan.

## Repository Structure

```text
fastapi-learning/
├── WEEK-1/                     # Python foundations (Days 1–5)
│   ├── DAY-1/                  # Setup, variables, data types, I/O, type conversion
│   ├── DAY-2/                  # Conditions, loops, collections (CLI student record)
│   ├── DAY-3/                  # Modular functions, imports, exception handling
│   ├── DAY-4/                  # OOP (Student & Course classes) and type hints
│   ├── DAY-5/                  # JSON files, virtual environment, Git, assessment
│   └── WEEK-1-ASSESSMENT/      # Week 1 assessment exercises
├── WEEK-2/                     # FastAPI & REST API development (Days 6–10)
│   ├── DAY-6/                  # REST API design note (api_design.md)
│   ├── DAY-7/                  # FastAPI setup, path & query parameters
│   ├── DAY-8/                  # Request bodies and Pydantic validation
│   ├── DAY-9/                  # In-memory CRUD with routers, schemas, services
│   └── DAY-10/                 # Dependencies, custom exceptions, OpenAPI docs
├── WEEK-3/                     # SQL fundamentals (Day 11)
│   └── DAY-11/
│       └── student_database.sql
├── student_api/                # Final Project (Days 12–20): Student Management API
│   ├── app/                    # FastAPI app, routes, core, db, models, schemas, services
│   ├── alembic/                # Database migrations
│   ├── tests/                  # Automated pytest suite
│   ├── .env.example
│   ├── alembic.ini
│   ├── pyproject.toml
│   ├── requirements.txt
│   └── README.md
├── requirements.txt
└── README.md
```

## Quick Start — Final Project (`student_api/`)

See [student_api/README.md](student_api/README.md) for full setup, configuration, Alembic migration, testing, and Ruff instructions.

```bash
source .venv/bin/activate
cd student_api
cp .env.example .env
alembic upgrade head
uvicorn app.main:app --reload
```

Interactive API docs: `http://127.0.0.1:8000/docs`

## Run Tests & Lint

```bash
cd student_api
python -m pytest -v
ruff check app tests
```
