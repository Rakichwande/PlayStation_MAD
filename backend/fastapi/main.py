from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from typing import List
from uuid import uuid4

app = FastAPI(title="Playstation Management - Dev API")

# Pydantic models
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str  # plain here for demo only — never store plaintext in prod

class UserOut(BaseModel):
    id: str
    name: str
    email: EmailStr
    role: str

# In-memory "database"
_users = {}

# Helpers
def _generate_id() -> str:
    return str(uuid4())

# Routes
@app.get("/users", response_model=List[UserOut])
def list_users():
    return list(_users.values())

@app.post("/users", response_model=UserOut, status_code=201)
def create_user(payload: UserCreate):
    # simple duplicate email check
    for u in _users.values():
        if u["email"].lower() == payload.email.lower():
            raise HTTPException(status_code=400, detail="Email already exists")
    user_id = _generate_id()
    # NOTE: in production you must hash the password (bcrypt) and persist to DB
    user_obj = {
        "id": user_id,
        "name": payload.name,
        "email": payload.email,
        "role": "user"
    }
    # store (password is ignored on output)
    _users[user_id] = user_obj
    return user_obj

@app.get("/users/{user_id}", response_model=UserOut)
def get_user(user_id: str):
    user = _users.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# Health check
@app.get("/health")
def health():
    return {"status": "ok"}
