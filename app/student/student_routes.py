from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.database.models import Question, StudentAnswer
from app.services.evaluator import evaluate

router = APIRouter()


@router.get("/questions")

def get_questions(db: Session = Depends(get_db)):

    return db.query(Question).all()


@router.post("/submit")

def submit_answer(
    student_name: str,
    question_id: int,
    answer: str,
    db: Session = Depends(get_db)
):

    question = db.query(Question).filter(
        Question.id == question_id
    ).first()

    score = evaluate(answer, question.correct_answer)

    record = StudentAnswer(
        student_name=student_name,
        question_id=question_id,
        student_answer=answer,
        score=score
    )

    db.add(record)

    db.commit()

    return {"score": score}