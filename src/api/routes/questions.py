from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload
from src.api.deps import get_db
from src.models import Question
from src.schemas.question import QuestionCreate, QuestionOut

router = APIRouter(prefix='/questions', tags=['Questions'])


@router.get('/', response_model=list[QuestionOut])
def list_questions(db: Session = Depends(get_db)):
    return db.query(Question).options(joinedload(Question.answers)).all()


@router.post('/', response_model=QuestionOut, status_code=status.HTTP_201_CREATED)
def create_question(payload: QuestionCreate, db: Session = Depends(get_db)):
    q = Question(text=payload.text)
    db.add(q)
    db.commit()
    db.refresh(q)
    return q


@router.get('/{question_id}', response_model=QuestionOut)
def get_question(question_id: int, db: Session = Depends(get_db)):
    q = db.query(Question).options(joinedload(Question.answers)).filter(Question.id == question_id).first()
    if not q:
        raise HTTPException(404, 'Question not found')
    return q


@router.delete('/{question_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_question(question_id: int, db: Session = Depends(get_db)):
    q = db.get(Question, question_id)
    if not q:
        raise HTTPException(404, 'Question not found')
    db.delete(q)
    db.commit()
