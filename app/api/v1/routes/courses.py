from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.core.deps import require_role
from app.models.course import Course
from app.schemas.course import CourseCreate, CourseOut
from app.services.file_service import save_file

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.post("/", response_model=CourseOut)
def create_course(data: CourseCreate, db: Session = Depends(get_db), _=Depends(require_role("admin", "teacher"))):
    course = Course(**data.model_dump())
    db.add(course)
    db.commit()
    db.refresh(course)
    return course

@router.get("/", response_model=List[CourseOut])
def get_courses(db: Session = Depends(get_db)):
    return db.query(Course).filter(Course.is_active == True).all()

@router.get("/{course_id}", response_model=CourseOut)
def get_course(course_id: int, db: Session = Depends(get_db)):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@router.put("/{course_id}", response_model=CourseOut)
def update_course(course_id: int, data: CourseCreate, db: Session = Depends(get_db), _=Depends(require_role("admin", "teacher"))):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    for key, value in data.model_dump().items():
        setattr(course, key, value)
    db.commit()
    db.refresh(course)
    return course

@router.delete("/{course_id}")
def delete_course(course_id: int, db: Session = Depends(get_db), _=Depends(require_role("admin"))):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    db.delete(course)
    db.commit()
    return {"message": "Course deleted"}

@router.post("/{course_id}/upload-thumbnail", response_model=CourseOut)
def upload_thumbnail(course_id: int, file: UploadFile = File(...), db: Session = Depends(get_db), _=Depends(require_role("admin", "teacher"))):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    course.thumbnail = save_file(file, "thumbnails")
    db.commit()
    db.refresh(course)
    return course

@router.post("/{course_id}/upload-material", response_model=CourseOut)
def upload_material(course_id: int, file: UploadFile = File(...), db: Session = Depends(get_db), _=Depends(require_role("admin", "teacher"))):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    course.material = save_file(file, "materials")
    db.commit()
    db.refresh(course)
    return course