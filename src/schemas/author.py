from pydantic import BaseModel, EmailStr
from typing import Optional

class AuthorBase(BaseModel):
    name: str
    email: str

class AuthorCreate(AuthorBase):
    pass

class AuthorUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None

class AuthorResponse(AuthorBase):
    id: int

    class Config:
        from_attributes = True