
from fastapi import Header, HTTPException


def verify_api_key(x_api_key: str | None = Header(default=None)):
    if x_api_key != "my-secret-key":
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing API key"
        )

    return x_api_key


def get_common_info():
    return {
        "application": "Student Management API",
        "version": "1.0.0"
    }
