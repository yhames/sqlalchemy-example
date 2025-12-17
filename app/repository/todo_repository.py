import logging

from sqlalchemy import text
from sqlalchemy.orm import Session

logger = logging.getLogger(__name__)


class ITodoRepository:
    def create(self, db: Session, title: str, owner_id: int):
        pass

    def find_by_id(self, db: Session, todo_id: int):
        pass

    def mark_completed(self, db: Session, todo_id: int):
        pass


class TodoRepository(ITodoRepository):
    def __init__(self):
        pass

    def create(self, db: Session, title: str, owner_id: int):
        sql = text(
            """
            INSERT INTO todos (title, completed, owner_id)
            VALUES (:title, false, :owner_id)
            RETURNING id, title, completed, owner_id
        """
        )
        result = db.execute(
            sql,
            {"title": title, "owner_id": owner_id},
        )
        return result.fetchone()

    def find_by_id(self, db: Session, todo_id: int):
        sql = text(
            """
            SELECT id, title, completed, owner_id
            FROM todos
            WHERE id = :id
            """
        )
        result = db.execute(sql, {"id": todo_id}).fetchone()
        return result

    def mark_completed(self, db: Session, todo_id: int):
        sql = text(
            """
            UPDATE todos
            SET completed = true
            WHERE id = :id
        """
        )
        db.execute(sql, {"id": todo_id})


def get_todo_repository() -> TodoRepository:
    return TodoRepository()
