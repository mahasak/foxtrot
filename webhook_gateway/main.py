from fastapi import FastAPI
from typing import List
from pydantic import BaseModel

# Define a data model for a to-do item
class Todo(BaseModel):
    id: int
    task: str
    completed: bool = False

# Create a FastAPI app instance
app = FastAPI()

# Sample to-do data
todos = [
    Todo(id=1, task="Learn FastAPI", completed=True),
    Todo(id=2, task="Build a to-do API", completed=True),
    Todo(id=3, task="Deploy the API", completed=False),
]

# Define a GET endpoint to retrieve all to-do items
@app.get("/todos", response_model=List[Todo])
async def get_todos():
    """Retrieves all to-do items."""
    return todos

# Define a POST endpoint to create a new to-do item
@app.post("/todos", response_model=Todo)
async def create_todo(todo: Todo):
    """Creates a new to-do item."""
    todos.append(todo)
    return todo