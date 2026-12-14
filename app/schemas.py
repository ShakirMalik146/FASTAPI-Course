from datetime import datetime
from uuid import UUID
from fastapi_users import schemas as user_schemas 

from pydantic import BaseModel, ConfigDict


class PostCreate(BaseModel):
    caption: str


class PostResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    caption: str | None
    url: str
    file_type: str
    file_name: str
    created_at: datetime 

class UserRead(user_schemas.BaseUser):
    pass 

class UserCreate(user_schemas.BaseUserCreate):
    pass

class UserUpdate(user_schemas.BaseUserUpdate):
    pass
