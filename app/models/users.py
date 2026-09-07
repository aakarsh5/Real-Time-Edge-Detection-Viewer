# Handle Single User
from dataclasses import dataclass
from pydantic import BaseModel, EmailStr, Field, field_validator

@dataclass
class User:
    id: int
    name: str
    email: EmailStr

class UserCreate(BaseModel):
    name: str = Field(min_length=3)
    email: EmailStr

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        if not value.strip():
            raise ValueError("Name can not be empty")
        return value.strip()


class UserUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=3)
    email: EmailStr | None = None

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        if not value.strip():
            raise ValueError("Name can not be empty")
        return value.strip() 