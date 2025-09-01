from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.api.deps import get_db
from src.models import Question, Answer
from src.schemas.answer import AnswerCreate, AnswerOut

router = APIRouter(prefix='/answers', tags=['Answers'])


@router.post('/questions/{question_id}/', response_model=AnswerOut, status_code=status.HTTP_201_CREATED)
def add_answer(question_id: int, payload: AnswerCreate, db: Session = Depends(get_db)):
    q = db.get(Question, question_id)
    if not q:
        raise HTTPException(400, 'Question does not exist')
    a = Answer(question_id=question_id, user_id=payload.user_id, text=payload.text)
    db.add(a)
    db.commit()
    db.refresh(a)
    return a


@router.get('/{answer_id}', response_model=AnswerOut)
def get_answer(answer_id: int, db: Session = Depends(get_db)):
    a = db.get(Answer, answer_id)
    if not a:
        raise HTTPException(404, 'Answer not found')
    return a


@router.delete('/{answer_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_answer(answer_id: int, db: Session = Depends(get_db)):
    a = db.get(Answer, answer_id)
    if not a:
        raise HTTPException(404, 'Answer not found')
    db.delete(a)
    db.commit()
