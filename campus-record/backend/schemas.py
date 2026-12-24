from datetime import date as Date
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator


class AttendanceInput(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    student_id: str = Field(min_length=1, max_length=60)
    student_name: str = Field(min_length=1, max_length=100)
    course: str = Field(min_length=1, max_length=100)
    date: str = Field(pattern=r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
    status: Literal["Present", "Absent", "Late"]

    @field_validator("date")
    @classmethod
    def calendar_date(cls, value):
        return Date.fromisoformat(value).isoformat()


class Attendance(AttendanceInput):
    id: UUID
    sync_status: Literal["Pending", "Synced"]
    revision: int
    deleted: bool
    created_at: str
    updated_at: str
