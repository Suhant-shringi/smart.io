from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Serve frontend
app.mount("/static", StaticFiles(directory="frontend"), name="static")


@app.get("/")
def read_root():
    return FileResponse("frontend/index.html")


# ------------------ DATA MODEL ------------------
class User(BaseModel):
    name: str
    email: str
    age: int


# Temporary storage
users: List[User] = []


# ------------------ API ------------------
@app.post("/users")
def add_user(user: User):
    users.append(user)
    return {"message": "User added successfully"}


@app.get("/users")
def get_users():
    return users


@app.delete("/users/{email}")
def delete_user(email: str):
    global users
    users = [u for u in users if u.email != email]
    return {"message": "User deleted successfully"}
