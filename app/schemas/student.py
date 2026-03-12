from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime

class StudentCreate(BaseModel):
    user_id: int
    phone: Optional[str] = None
    address: Optional[str] = None
    date_of_birth: Optional[date] = None

class StudentOut(BaseModel):
    id: int
    user_id: int
    phone: Optional[str]
    address: Optional[str]
    date_of_birth: Optional[date]
    created_at: datetime

    class Config:
        from_attributes = True