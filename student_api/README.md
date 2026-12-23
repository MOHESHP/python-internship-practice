
# Student Management API

A backend REST API built using FastAPI and SQLAlchemy. It provides student and course management, authentication, role-based authorization, database migrations, logging, and automated tests.

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Alembic
- Pydantic
- JWT Authentication
- Pytest
- Ruff

## Project Structure

```text
student_api/
│
├── app/
│   ├── api/
│   │   └── routes/
│   ├── core/
│   ├── db/
│   ├── dependencies/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   └── main.py
│
├── alembic/
│   └── versions/
│
├── tests/
├── .env.example
├── alembic.ini
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Clone or download the project

Open the project directory in your terminal.

### 2. Activate the virtual environment

If using the existing learning environment:

```bash
cd ~/fastapi-learning
source .venv/bin/activate
cd student_api
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

Copy the example:

```bash
cp .env.example .env
```

Update the values in `.env`:

```env
DATABASE_URL=sqlite:///./students.db
SECRET_KEY=your-own-secret-key
ALGORITHM=HS256
```

Use a strong, private secret key. Never commit `.env` to GitHub.

### 5. Run database migrations

```bash
alembic upgrade head
```

### 6. Start the development server

```bash
uvicorn app.main:app --reload
```

The API will be available at:

http://127.0.0.1:8000

### 7. API documentation

Open the interactive Swagger documentation:

http://127.0.0.1:8000/docs

## Running Tests

Run the automated test suite:

```bash
python -m pytest -v
```

## Code Quality

Check for linting errors:

```bash
ruff check app tests
```

Format the code:

```bash
ruff format app tests
```

Verify formatting:

```bash
ruff format --check app tests
```

## Database Migrations

Create a new migration after changing database models:

```bash
alembic revision --autogenerate -m "describe your changes"
```

Apply migrations:

```bash
alembic upgrade head
```

Check the current migration:

```bash
alembic current
```

## Features

- Student CRUD operations
- Course management
- Student-course relationships
- User registration and login
- Password hashing
- JWT-based authentication
- Role-based authorization
- Database migrations using Alembic
- Centralized configuration
- Logging and error handling
- Automated API tests
