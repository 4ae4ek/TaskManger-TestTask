import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_read_root(async_client: AsyncClient):
    response = await async_client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


@pytest.mark.asyncio
async def test_health_check(async_client: AsyncClient):
    response = await async_client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


@pytest.mark.asyncio
async def test_create_task(async_client: AsyncClient):
    task_data = {
        "title": "Test Task",
        "description": "Test Description"
    }
    response = await async_client.post("/tasks/", json=task_data)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["description"] == "Test Description"
    assert data["status"] == "создано"
    assert "id" in data


@pytest.mark.asyncio
async def test_get_tasks(async_client: AsyncClient):
    response = await async_client.get("/tasks/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
