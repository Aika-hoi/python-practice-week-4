from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from . import models, schemas, auth

# Работа с пользователями
async def get_user_by_username(db: AsyncSession, username: str):
    result = await db.execute(select(models.User).filter(models.User.username == username))
    return result.scalars().first()

async def create_user(db: AsyncSession, user: schemas.UserCreate):
    hashed_password = auth.get_password_hash(user.password)
    db_user = models.User(username=user.username, hashed_password=hashed_password)
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user

# Работа с задачами
async def get_tasks(db: AsyncSession, owner_id: int):
    result = await db.execute(select(models.Task).filter(models.Task.owner_id == owner_id))
    return result.scalars().all()

async def create_task(db: AsyncSession, task: schemas.TaskCreate, owner_id: int):
    # Используем model_dump() для Pydantic v2
    db_task = models.Task(**task.model_dump(), owner_id=owner_id)
    db.add(db_task)
    await db.commit()
    await db.refresh(db_task)
    return db_task

async def delete_task(db: AsyncSession, task_id: int, owner_id: int):
    result = await db.execute(
        select(models.Task).filter(models.Task.id == task_id, models.Task.owner_id == owner_id)
    )
    db_task = result.scalars().first()
    if db_task:
        await db.delete(db_task)
        await db.commit()
        return True
    return False