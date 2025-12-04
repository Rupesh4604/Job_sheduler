from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from celery.result import AsyncResult
from .tasks import process_data

app = FastAPI(title="Distributed Scheduler")

class JobRequest(BaseModel):
    id: str
    data: dict

@app.post("/submit-job")
async def submit_job(job: JobRequest):
    # Non-blocking push to Redis
    task = process_data.delay(job.model_dump())
    return {"task_id": task.id, "status": "queued"}

@app.get("/status/{task_id}")
async def get_status(task_id: str):
    task_result = AsyncResult(task_id)
    return {
        "task_id": task_id,
        "status": task_result.status,
        "result": task_result.result
    }