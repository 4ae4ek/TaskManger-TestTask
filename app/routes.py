from typing import List
from uuid import UUID
from fastapi import APIRouter, HTTPException, Query, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import Task, TaskCreate, TaskUpdate
from app.database import get_db
from app.repository import TaskRepository

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("/", response_model=Task, status_code=201)
async def create_task(
    task: TaskCreate,
    session: AsyncSession = Depends(get_db)
):
    repo = TaskRepository(session)
    task_model = await repo.create(task)
    return Task.model_validate(task_model)


@router.get("/{task_id}", response_model=Task)
async def get_task(
    task_id: UUID,
    session: AsyncSession = Depends(get_db)
):
    repo = TaskRepository(session)
    task = await repo.get_by_id(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return Task.model_validate(task)


@router.get("/", response_model=List[Task])
async def get_tasks(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    session: AsyncSession = Depends(get_db)
):
    repo = TaskRepository(session)
    tasks = await repo.get_all(skip=skip, limit=limit)
    return [Task.model_validate(task) for task in tasks]


@router.put("/{task_id}", response_model=Task)
async def update_task(
    task_id: UUID,
    task_update: TaskUpdate,
    session: AsyncSession = Depends(get_db)
):
    repo = TaskRepository(session)
    task = await repo.update(task_id, task_update)
    if not task:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return Task.model_validate(task)


@router.delete("/{task_id}", status_code=204)
async def delete_task(
    task_id: UUID,
    session: AsyncSession = Depends(get_db)
):
    repo = TaskRepository(session)
    success = await repo.delete(task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Задача не найдена")
