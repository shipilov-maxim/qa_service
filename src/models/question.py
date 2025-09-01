from datetime import datetime, UTC
from sqlalchemy import Integer, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.models.base import Base
from src.models.answer import Answer


class Question(Base):
    __tablename__ = 'questions'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    text: Mapped[str] = mapped_column(String(2000), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
    answers: Mapped[list['Answer']] = relationship('Answer', back_populates='question', cascade='all, delete-orphan',
                                                   passive_deletes=True)
