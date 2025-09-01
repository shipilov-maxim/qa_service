from datetime import datetime
from pydantic import BaseModel, Field


class AnswerCreate(BaseModel):
    user_id: str = Field(min_length=1, max_length=64)
    text: str = Field(min_length=1, max_length=5000)


class AnswerOut(BaseModel):
    id: int
    question_id: int
    user_id: str
    text: str
    created_at: datetime
    model_config = {'from_attributes': True}
