from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CourseCreate(BaseModel):
    title: str
    description: Optional[str] = None
    price: float = 0.0
    category_id: int
    teacher_id: int

class CourseOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    price: float
    thumbnail: Optional[str]
    material: Optional[str]
    is_active: bool
    category_id: int
    teacher_id: int
    created_at: datetime

    class Config:
        from_attributes = True