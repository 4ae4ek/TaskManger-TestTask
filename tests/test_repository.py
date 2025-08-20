import pytest
from uuid import uuid4
from sqlalchemy.ext.asyncio import AsyncSession
from app.repository import TaskRepository
from app.models import TaskCreate, TaskUpdate, TaskStatus


@pytest.mark.asyncio
async def test_create_task(db_session: AsyncSession):
    repo = TaskRepository(db_session)
    task_create = TaskCreate(title="New Task", description="Test Description")
    new_task = await repo.create(task_create)
    assert new_task.id is not None
    assert new_task.title == "New Task"
    assert new_task.description == "Test Description"
    assert new_task.status == TaskStatus.CREATED


@pytest.mark.asyncio
async def test_get_task_by_id(db_session: AsyncSession):
    repo = TaskRepository(db_session)
    task_create = TaskCreate(title="Gettable Task")
    created_task = await repo.create(task_create)
    retrieved_task = await repo.get_by_id(created_task.id)
    assert retrieved_task is not None
    assert retrieved_task.id == created_task.id
    assert retrieved_task.title == "Gettable Task"


@pytest.mark.asyncio
async def test_get_nonexistent_task(db_session: AsyncSession):
    repo = TaskRepository(db_session)
    non_existent_id = uuid4()
    task = await repo.get_by_id(non_existent_id)
    assert task is None


@pytest.mark.asyncio
async def test_get_all_tasks(db_session: AsyncSession):
    repo = TaskRepository(db_session)
    for i in range(5):
        await repo.create(TaskCreate(title=f"Task {i}"))
    tasks = await repo.get_all(skip=1, limit=3)
    assert len(tasks) == 3
    assert tasks[0].title == "Task 1"


@pytest.mark.asyncio
async def test_update_task(db_session: AsyncSession):
    repo = TaskRepository(db_session)
    task_create = TaskCreate(title="Initial Title")
    task_to_update = await repo.create(task_create)
    update_data = TaskUpdate(title="Updated Title", status=TaskStatus.IN_PROGRESS)
    updated_task = await repo.update(task_to_update.id, update_data)
    assert updated_task.title == "Updated Title"
    assert updated_task.status == TaskStatus.IN_PROGRESS


@pytest.mark.asyncio
async def test_delete_task(db_session: AsyncSession):
    repo = TaskRepository(db_session)
    task_create = TaskCreate(title="Task to Delete")
    task_to_delete = await repo.create(task_create)
    is_deleted = await repo.delete(task_to_delete.id)
    assert is_deleted is True
    assert await repo.get_by_id(task_to_delete.id) is None


@pytest.mark.asyncio
async def test_delete_nonexistent_task(db_session: AsyncSession):
    repo = TaskRepository(db_session)
    non_existent_id = uuid4()
    is_deleted = await repo.delete(non_existent_id)
    assert is_deleted is False


@pytest.mark.asyncio
async def test_task_count(db_session: AsyncSession):
    repo = TaskRepository(db_session)
    initial_count = await repo.count()
    await repo.create(TaskCreate(title="Count Task 1"))
    await repo.create(TaskCreate(title="Count Task 2"))
    final_count = await repo.count()
    assert initial_count == 0
    assert final_count == 2
