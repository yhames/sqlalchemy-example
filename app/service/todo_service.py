import logging

from fastapi import Depends
from sqlalchemy.orm import Session

from app.repository import get_todo_repository
from app.repository.todo_repository import ITodoRepository

logger = logging.getLogger(__name__)


class ITodoService:
    def create_todo(self, db: Session, title: str, owner_id: int):
        pass

    def complete_todo(self, db: Session, todo_id: int):
        pass


class TodoService(ITodoService):
    def __init__(self, todo_repository: ITodoRepository):
        self.todo_repository = todo_repository

    def create_todo(self, db: Session, title: str, owner_id: int):
        try:
            result = self.todo_repository.create(db, title, owner_id)
            db.commit()
            return result
        except Exception as e:
            db.rollback()
            raise e

    def complete_todo(self, db: Session, todo_id: int):
        try:
            todo = self.todo_repository.find_by_id(db, todo_id)
            if not todo:
                raise ValueError(f"Todo with id {todo_id} not found")
            self.todo_repository.mark_completed(db, todo_id)
            db.commit()
        except Exception as e:
            db.rollback()
            raise e


def get_todo_service(
    todo_repository: ITodoRepository = Depends(get_todo_repository),
) -> ITodoService:
    return TodoService(todo_repository)
