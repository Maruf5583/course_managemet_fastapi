from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TeacherCreate(BaseModel):
    user_id: int
    bio: Optional[str] = None
    phone: Optional[str] = None
    expertise: Optional[str] = None

class TeacherOut(BaseModel):
    id: int
    user_id: int
    bio: Optional[str]
    phone: Optional[str]
    expertise: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True