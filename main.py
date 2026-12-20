
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="My Docker FastAPI Project")


class User(BaseModel):
    name: str


@app.get("/")
def home():
    return {"message": "FastAPI is running inside Docker!"}


@app.post("/greet")
def greet_user(user: User):
    return {
        "message": f"Hello {user.name}! Welcome to FastAPI and Docker."
    }
