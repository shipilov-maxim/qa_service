from fastapi import FastAPI
from src.api.routes import questions, answers

app = FastAPI(title='Q&A Service')
app.include_router(questions.router)
app.include_router(answers.router)
