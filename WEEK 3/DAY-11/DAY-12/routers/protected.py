from fastapi import APIRouter, Depends
from auth.dependencies import get_current_admin
from auth.dependencies import get_current_user

router = APIRouter(
    prefix="/protected",
    tags=["Protected"]
)


@router.get("/profile")
def get_profile(
    current_user: str = Depends(get_current_user)
):
    return {
        "message": "You have accessed a protected endpoint!",
        "username": current_user
    }

@router.get("/admin")
def admin_dashboard(
    current_admin = Depends(get_current_admin)
):
    return {
        "message": "Welcome to the admin dashboard!",
        "username": current_admin.username,
        "role": current_admin.role
    }