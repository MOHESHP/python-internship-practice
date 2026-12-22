
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

import models
from models import Student, Course
from routers import protected
from routers.students import router as students_router
from routers.courses import router as courses_router
from auth import router as auth_router

from logging_config import logger
from external_api import fetch_external_data


app = FastAPI(
    title="Student Management API",
    description="FastAPI with SQLAlchemy and SQLite",
    version="1.0.0",
)

logger.info("FastAPI application started")


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Global unexpected error handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.exception(
        "Unexpected error occurred while processing %s",
        request.url.path
    )

    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )


# Health check
@app.get("/health", tags=["Health"])
def health_check():
    logger.info("Health check requested")

    return {
        "status": "healthy",
        "message": "API is running successfully"
    }


# External API
@app.get("/external-data", tags=["External API"])
async def get_external_data():
    result = await fetch_external_data()

    if "error" in result:
        raise HTTPException(
            status_code=503,
            detail=result["error"]
        )

    return result

# Connect routers
app.include_router(students_router)
app.include_router(courses_router)
app.include_router(protected.router)
app.include_router(auth_router.router)


# Home
@app.get("/")
def home():
    return {
        "message": "Student Management API is running!"
    }
