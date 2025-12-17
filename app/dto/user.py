from pydantic import BaseModel, Field


class UserResponse(BaseModel):
    id: int = Field(..., description="The unique identifier of the user")
    username: str = Field(..., description="The username of the user")

    class Config:
        from_attributes = True


class CreateUserRequest(BaseModel):
    username: str = Field(..., description="The username of the user")


class CreateUserResponse(BaseModel):
    id: int = Field(..., description="The unique identifier of the user")
    username: str = Field(..., description="The username of the user")

    class Config:
        from_attributes = True
