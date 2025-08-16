from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Educational API",
             description="A simple API to demonstrate API concepts",
             version="1.0.0")

# In-memory database for demonstration
fake_db = [
    {"id": 1, "name": "Learn Python", "completed": False},
    {"id": 2, "name": "Build an API", "completed": False},
]

class Task(BaseModel):
    name: str
    description: Optional[str] = None
    completed: bool = False

class TaskUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None

# 1. GET endpoint - Retrieve data
@app.get("/")
async def root():
    return {
        "message": "Welcome to the Educational API!",
        "endpoints": [
            "GET / - This welcome message",
            "GET /tasks - Get all tasks",
            "POST /tasks - Create a new task",
            "PUT /tasks/{task_id} - Replace a task",
            "PATCH /tasks/{task_id} - Partially update a task",
            "DELETE /tasks/{task_id} - Delete a task"
        ]
    }

# 2. GET endpoint - List tasks
@app.get("/tasks")
async def get_tasks():
    return {"tasks": fake_db}

# 3. POST endpoint to create a new task
@app.post("/tasks")
async def create_task(task: Task):
    # Simple example of validation and error handling
    if any(t["name"].lower() == task.name.lower() for t in fake_db):
        raise HTTPException(status_code=400, detail="Task already exists")
    new_task = {"id": len(fake_db) + 1, **task.dict()}
    fake_db.append(new_task)
    return {"message": "Task created successfully", "task": new_task}

# 4. PUT endpoint to replace a task
@app.put("/tasks/{task_id}")
async def replace_task(task_id: int, task: Task):
    for idx, existing in enumerate(fake_db):
        if existing["id"] == task_id:
            # Prevent duplicate names when replacing
            if any(t["name"].lower() == task.name.lower() and t["id"] != task_id for t in fake_db):
                raise HTTPException(status_code=400, detail="Task name already exists")
            updated = {"id": task_id, **task.dict()}
            fake_db[idx] = updated
            return {"message": "Task replaced successfully", "task": updated}
    raise HTTPException(status_code=404, detail="Task not found")

# 5. PATCH endpoint to partially update a task
@app.patch("/tasks/{task_id}")
async def update_task(task_id: int, task_update: TaskUpdate):
    for idx, existing in enumerate(fake_db):
        if existing["id"] == task_id:
            update_data = task_update.dict(exclude_unset=True)
            # Prevent duplicate names when updating
            if "name" in update_data:
                if any(t["name"].lower() == update_data["name"].lower() and t["id"] != task_id for t in fake_db):
                    raise HTTPException(status_code=400, detail="Task name already exists")
            updated = {**existing, **update_data}
            fake_db[idx] = updated
            return {"message": "Task updated successfully", "task": updated}
    raise HTTPException(status_code=404, detail="Task not found")

# 6. DELETE endpoint to remove a task
@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int):
    for idx, existing in enumerate(fake_db):
        if existing["id"] == task_id:
            removed = fake_db.pop(idx)
            return {"message": "Task deleted successfully", "task": removed}
    raise HTTPException(status_code=404, detail="Task not found")
