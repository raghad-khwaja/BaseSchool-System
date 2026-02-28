
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database_session.session import SessionLocal
from app.models.mark import Mark
from app.schemas.mark import MarkCreate, MarkResponse

router = APIRouter()

def get_database_session():
    database_session = SessionLocal()
    try:
        yield database_session
    finally:
        database_session.close()

@router.post("/", response_model=MarkResponse)
def create_mark(mark: MarkCreate, database_session: Session = Depends(get_database_session)):
    database_session_mark = Mark(**mark.dict())
    database_session.add(database_session_mark)
    database_session.commit()
    database_session.refresh(database_session_mark)
    return database_session_mark

@router.get("/", response_model=list[MarkResponse])
def get_marks(database_session: Session = Depends(get_database_session)):
    return database_session.query(Mark).all()

@router.delete("/{mark_id}")
def delete_mark(mark_id: int, database_session: Session = Depends(get_database_session)):
    mark = database_session.query(Mark).get(mark_id)
    database_session.delete(mark)
    database_session.commit()
    return {"message": "Deleted"}
