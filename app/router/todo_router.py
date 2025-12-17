import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config import get_settings
from app.persistence import get_db
from app.service import get_todo_service, ITodoService

logger = logging.getLogger(__name__)
settings = get_settings()

router = APIRouter(
    prefix="/todos",
    tags=["todo"],
)


@router.post("/")
def create_todo(
    title: str,
    owner_id: int,
    db: Session = Depends(get_db),
    service: ITodoService = Depends(get_todo_service),
):
    todo = service.create_todo(db, title, owner_id)
    return {
        "id": todo.id,
        "title": todo.title,
        "completed": todo.completed,
        "owner_id": todo.owner_id,
    }


@router.post("/{todo_id}/complete")
def complete_todo(
    todo_id: int,
    db: Session = Depends(get_db),
    service: ITodoService = Depends(get_todo_service),
):
    try:
        service.complete_todo(db, todo_id)
        return {"message": f"Todo with id {todo_id} marked as completed"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
