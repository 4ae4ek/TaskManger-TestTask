from typing import List, Optional
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete, func
from app.models import TaskModel, TaskCreate, TaskUpdate


class TaskRepository:
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def create(self, task_data: TaskCreate) -> TaskModel:
        task = TaskModel(**task_data.model_dump())
        self.session.add(task)
        await self.session.commit()
        await self.session.refresh(task)
        return task
    
    async def get_by_id(self, task_id: UUID) -> Optional[TaskModel]:
        result = await self.session.execute(
            select(TaskModel).where(TaskModel.id == task_id)
        )
        return result.scalar_one_or_none()
    
    async def get_all(self, skip: int = 0, limit: int = 100) -> List[TaskModel]:
        result = await self.session.execute(
            select(TaskModel).offset(skip).limit(limit)
        )
        return result.scalars().all()
    
    async def update(self, task_id: UUID, task_data: TaskUpdate) -> Optional[TaskModel]:
        update_data = task_data.model_dump(exclude_unset=True)
        if not update_data:
            return await self.get_by_id(task_id)
        
        await self.session.execute(
            update(TaskModel)
            .where(TaskModel.id == task_id)
            .values(**update_data)
        )
        await self.session.commit()
        return await self.get_by_id(task_id)
    
    async def delete(self, task_id: UUID) -> bool:
        result = await self.session.execute(
            delete(TaskModel).where(TaskModel.id == task_id)
        )
        await self.session.commit()
        return result.rowcount > 0
    
    async def count(self) -> int:
        result = await self.session.execute(
            select(func.count(TaskModel.id))
        )
        return result.scalar_one()
