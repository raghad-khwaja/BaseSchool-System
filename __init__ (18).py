
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database_session.session import SessionLocal
from app.models.subject import Subject
from app.schemas.subject import SubjectCreate, SubjectResponse

router = APIRouter()

def get_database_session():
    database_session = SessionLocal()
    try:
        yield database_session
    finally:
        database_session.close()

@router.post("/", response_model=SubjectResponse)
def create_subject(subject: SubjectCreate, database_session: Session = Depends(get_database_session)):
    database_session_subject = Subject(**subject.dict())
    database_session.add(database_session_subject)
    database_session.commit()
    database_session.refresh(database_session_subject)
    return database_session_subject

@router.get("/", response_model=list[SubjectResponse])
def get_subjects(database_session: Session = Depends(get_database_session)):
    return database_session.query(Subject).all()

@router.delete("/{subject_id}")
def delete_subject(subject_id: int, database_session: Session = Depends(get_database_session)):
    subject = database_session.query(Subject).get(subject_id)
    database_session.delete(subject)
    database_session.commit()
    return {"message": "Deleted"}
