import sqlite3
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from . import config, database
from .routes import attendance, sync
from .services.attendance_service import DuplicateRecord, MissingRecord


@asynccontextmanager
async def lifespan(app):
    database.initialize()
    yield


app = FastAPI(title="Campus Record", lifespan=lifespan, docs_url=None, redoc_url=None)
app.include_router(attendance.router)
app.include_router(sync.router)


@app.exception_handler(DuplicateRecord)
async def duplicate(request, error):
    return JSONResponse({"detail": "Attendance already exists for this student, class and date."}, 409)


@app.exception_handler(MissingRecord)
async def missing(request, error):
    return JSONResponse({"detail": "Attendance record not found."}, 404)


@app.exception_handler(sqlite3.Error)
async def unavailable(request, error):
    return JSONResponse({"detail": "Local database unavailable. Please retry."}, 503)


app.mount("/", StaticFiles(directory=config.FRONTEND, html=True), name="frontend")
