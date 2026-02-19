from pydantic import BaseModel
from typing import Optional

# Базовые поля задачи
class TaskBase(BaseModel):
    title: str
    description: Optional[str] = ""

class TaskCreate(TaskBase):
    pass

# Как задача выглядит при выдаче из базы
class Task(TaskBase):
    id: int
    completed: bool
    owner_id: int

    class Config:
        from_attributes = True

# Базовые поля пользователя
class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    class Config:
        from_attributes = True