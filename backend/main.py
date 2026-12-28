import os
from datetime import date
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from supabase import create_client
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise RuntimeError("Supabase credentials are missing")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

app = FastAPI(title="Offline Campus Record API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:8164"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Attendance(BaseModel):
    student: str
    date: date
    status: str
    group_name: str | None = None
    subject: str | None = None
    notes: str | None = None


@app.get("/")
def home():
    return {"message": "Campus Record API is running"}


@app.get("/attendance")
def get_attendance():
    try:
        response = (
            supabase.table("attendance")
            .select("*")
            .order("date", desc=True)
            .execute()
        )
        return response.data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/attendance")
def add_attendance(record: Attendance):
    if record.status not in ["Present", "Absent"]:
        raise HTTPException(status_code=400, detail="Invalid attendance status")

    try:
        response = (
            supabase.table("attendance")
            .insert(record.model_dump(mode="json"))
            .execute()
        )
        return response.data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))