from enum import Enum
from uuid import UUID, uuid4
from sqlalchemy import Column, String, Enum as SQLEnum, Text
from sqlalchemy.dialects.postgresql import UUID as PostgresUUID
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from app.database import Base


class TaskStatus(str, Enum):
    CREATED = "создано"
    IN_PROGRESS = "в работе"
    COMPLETED = "завершено"


class TaskModel(Base):
    __tablename__ = "tasks"

    id = Column(PostgresUUID(as_uuid=True), primary_key=True, default=uuid4)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    status = Column(SQLEnum(TaskStatus), nullable=False, default=TaskStatus.CREATED)


class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    status: TaskStatus = Field(default=TaskStatus.CREATED)


class TaskCreate(TaskBase):
    pass


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    status: Optional[TaskStatus] = Field(None)


class Task(TaskBase):
    id: UUID = Field(default_factory=uuid4)

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "title": "Создать API",
                "description": "Разработать REST API для управления задачами",
                "status": "создано",
            }
        },
    )
