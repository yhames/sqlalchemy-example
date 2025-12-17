from typing import Optional

from pydantic import BaseModel, Field


class TodoResponse(BaseModel):
    id: int = Field(..., description="The unique identifier of the todo item")
    title: str = Field(..., description="The title of the todo item")
    completed: bool = Field(False, description="The completion status of the todo item")
    owner_id: int = Field(..., description="The unique identifier of the owner user")

    class Config:
        from_attributes = True


class CreateTodoRequest(BaseModel):
    title: str = Field(..., description="The title of the todo item")
    completed: bool = Field(False, description="The completion status of the todo item")


class CreateTodoResponse(BaseModel):
    id: int = Field(..., description="The unique identifier of the todo item")
    title: str = Field(..., description="The title of the todo item")
    completed: bool = Field(False, description="The completion status of the todo item")
    owner_id: int = Field(..., description="The unique identifier of the owner user")

    class Config:
        from_attributes = True


class UpdateTodoRequest(BaseModel):
    title: Optional[str] = Field(None, description="The title of the todo item")
    completed: Optional[bool] = Field(
        None, description="The completion status of the todo item"
    )


class UpdateTodoResponse(BaseModel):
    id: int = Field(..., description="The unique identifier of the todo item")
    title: str = Field(..., description="The title of the todo item")
    completed: bool = Field(False, description="The completion status of the todo item")
    owner_id: int = Field(..., description="The unique identifier of the owner user")

    class Config:
        from_attributes = True
