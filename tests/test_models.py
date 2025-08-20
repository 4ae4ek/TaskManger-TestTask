import pytest
from uuid import UUID
from app.models import Task, TaskCreate, TaskUpdate, TaskStatus


def test_task_status_enum():
    assert TaskStatus.CREATED.value == "создано"
    assert TaskStatus.IN_PROGRESS.value == "в работе"
    assert TaskStatus.COMPLETED.value == "завершено"


def test_task_create_valid():
    task_data = {
        "title": "Valid Task",
        "description": "A valid description.",
        "status": TaskStatus.CREATED,
    }
    task = TaskCreate(**task_data)
    assert task.title == "Valid Task"
    assert task.description == "A valid description."
    assert task.status == TaskStatus.CREATED


def test_task_create_defaults():
    task = TaskCreate(title="Default Task")
    assert task.description is None
    assert task.status == TaskStatus.CREATED


@pytest.mark.parametrize(
    "title",
    [
        "",
        "a" * 201,
    ],
)
def test_task_create_invalid_title(title):
    with pytest.raises(ValueError):
        TaskCreate(title=title)


def test_task_update_valid():
    task_update = TaskUpdate(title="Updated Title", status=TaskStatus.COMPLETED)
    assert task_update.title == "Updated Title"
    assert task_update.status == TaskStatus.COMPLETED
    assert task_update.description is None


def test_task_model():
    task = Task(title="Full Task")
    assert isinstance(task.id, UUID)
    assert task.status == TaskStatus.CREATED
