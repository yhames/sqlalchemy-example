from fastapi import APIRouter

from app.config import get_settings

router = APIRouter(
    prefix="/users",
    tags=["user"],
)

settings = get_settings()
