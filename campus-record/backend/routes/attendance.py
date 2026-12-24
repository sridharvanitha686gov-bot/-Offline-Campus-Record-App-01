from uuid import UUID

from fastapi import APIRouter

from ..schemas import Attendance, AttendanceInput
from ..services import attendance_service as service

router = APIRouter(prefix="/api/attendance", tags=["Attendance"])


@router.get("", response_model=list[Attendance])
def records():
    return service.list_records()


@router.post("", status_code=201, response_model=Attendance)
def create(data: AttendanceInput):
    return service.save(data)


@router.put("/{id}", response_model=Attendance)
def update(id: UUID, data: AttendanceInput):
    return service.save(data, id)


@router.delete("/{id}", response_model=Attendance)
def delete(id: UUID):
    return service.delete(id)
