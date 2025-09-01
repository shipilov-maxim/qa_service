from datetime import datetime
from pydantic import BaseModel, Field


class QuestionBase(BaseModel):
    text: str = Field(min_length=1, max_length=2000)


class QuestionCreate(QuestionBase):
    pass


class AnswerOut(BaseModel):
    id: int
    question_id: int
    user_id: str
    text: str
    created_at: datetime
    model_config = {'from_attributes': True}


class QuestionOut(BaseModel):
    id: int
    text: str
    created_at: datetime
    answers: list[AnswerOut] = []
    model_config = {'from_attributes': True}
