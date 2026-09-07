# Handle Single User
from dataclasses import dataclass
from pydantic import BaseModel

@dataclass
class user:
    id: int
    name: str
    email: str

class UserCreate(BaseModel):
    name: str
    email: str

class UserUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
