import json
import sqlite3
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from app.services.evaluator import evaluate_answer, calculate_grade
from app.services.question_generator import generate_questions

router = APIRouter(prefix="/evaluate", tags=["Evaluation"])

class AnswerSubmission(BaseModel):
    question_type: str
    student_answer: str
    correct_answer: Optional[str] = None
    answer: Optional[str] = None
    model_answer: Optional[str] = None

class ExamSubmission(BaseModel):
    exam_id: str
    student_id: str
    answers: List[AnswerSubmission]

class GenEvalRequest(BaseModel):
    topic: str
    qtype: str
    bloom: str
    student_answer: str

def store_result(exam_id: str, student_id: str, score: float, grade: str, details: list):
    try:
        conn = sqlite3.connect("exam.db")
        c = conn.cursor()
        c.execute("INSERT INTO results (exam_id, student_id, score, grade, details) VALUES (?, ?, ?, ?, ?)",
                  (exam_id, student_id, score, grade, json.dumps(details)))
        conn.commit()
        conn.close()
    except Exception as e:
        print("Database error:", e)

def get_db_result(exam_id: str, student_id: str):
    try:
        conn = sqlite3.connect("exam.db")
        c = conn.cursor()
        c.execute("SELECT score, grade, details FROM results WHERE exam_id=? AND student_id=? ORDER BY id DESC LIMIT 1", (exam_id, student_id))
        row = c.fetchone()
        conn.close()
        if row:
            return {"exam_id": exam_id, "student_id": student_id, "score": row[0], "grade": row[1], "details": json.loads(row[2])}
    except Exception as e:
        print("Database error:", e)
    return None

@router.post("/submit-exam")
def submit_exam(submission: ExamSubmission):
    evaluations = []
    total_score = 0.0
    for i, ans in enumerate(submission.answers):
        
        # Handle different answer field names
        correct = ans.correct_answer or ans.answer or ans.model_answer
        if not correct:
            raise HTTPException(status_code=400, detail=f"No correct answer provided for question {i}")
            
        eval_result = evaluate_answer(ans.question_type, ans.student_answer, correct)
        evaluations.append({
            "question_index": i,
            "evaluation": eval_result
        })
        total_score += eval_result["score"]
        
    final_score = total_score / len(submission.answers) if submission.answers else 0.0
    final_grade = calculate_grade(final_score)
    
    result_data = {
        "student_id": submission.student_id,
        "exam_id": submission.exam_id,
        "final_score": round(final_score, 2),
        "final_grade": final_grade,
        "details": evaluations
    }
    
    store_result(submission.exam_id, submission.student_id, final_score, final_grade, evaluations)
    
    return result_data

@router.get("/results/{exam_id}/{student_id}")
def get_results(exam_id: str, student_id: str):
    res = get_db_result(exam_id, student_id)
    if res:
        return res
    raise HTTPException(status_code=404, detail="Result not found")

@router.post("/generate-and-evaluate")
def generate_and_evaluate(req: GenEvalRequest):
    try:
        questions = generate_questions(req.topic, req.qtype, req.bloom, 1)
        if not questions:
            raise Exception("Failed to generate question")
        
        q = questions[0]
        correct = q.get("model_answer")
        
        eval_result = evaluate_answer(req.qtype, req.student_answer, correct)
        
        return {
            "generated_question": q,
            "evaluation": eval_result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))