
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database_session.session import SessionLocal
from app.models.major import Major
from app.schemas.major import MajorCreate, MajorResponse

router = APIRouter()

def get_database_session():
    database_session = SessionLocal()
    try:
        yield database_session
    finally:
        database_session.close()

@router.post("/", response_model=MajorResponse)
def create_major(major: MajorCreate, database_session: Session = Depends(get_database_session)):
    database_session_major = Major(**major.dict())
    database_session.add(database_session_major)
    database_session.commit()
    database_session.refresh(database_session_major)
    return database_session_major

@router.get("/", response_model=list[MajorResponse])
def get_majors(database_session: Session = Depends(get_database_session)):
    return database_session.query(Major).all()

@router.delete("/{major_id}")
def delete_major(major_id: int, database_session: Session = Depends(get_database_session)):
    major = database_session.query(Major).get(major_id)
    database_session.delete(major)
    database_session.commit()
    return {"message": "Deleted"}
