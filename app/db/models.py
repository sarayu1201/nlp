
# app/models.py
from pydantic import BaseModel
from typing import List, Dict, Optional, Any
from datetime import datetime

class Question(BaseModel):
    """Model for storing a single question"""
    id: int
    text: str
    type: str  # "MCQ", "fill", "short"
    options: Optional[Dict[str, str]] = None  # For MCQ: {"A": "option text", ...}
    bloom_level: str
    topic: str
    created_at: datetime = datetime.now()

class CorrectAnswer(BaseModel):
    """Model for storing correct answers"""
    question_id: int
    correct_answer: str  # For MCQ: the letter (A/B/C/D) or text
    explanation: Optional[str] = None
    marks: int = 10  # Default marks per question

class StudentAnswer(BaseModel):
    """Model for storing student's answer"""
    question_id: int
    student_id: str
    answer: str  # Student's response
    submitted_at: datetime = datetime.now()

class EvaluationResult(BaseModel):
    """Model for storing evaluation results"""
    question_id: int
    student_id: str
    student_answer: str
    correct_answer: str
    is_correct: bool
    similarity_score: Optional[float] = None
    marks_obtained: float
    total_marks: int = 10
    feedback: Optional[str] = None

class ExamSubmission(BaseModel):
    """Model for exam submission request"""
    exam_id: str
    student_id: str
    answers: Dict[int, str]  # {question_id: student_answer}

class ExamResult(BaseModel):
    """Model for complete exam results"""
    exam_id: str
    student_id: str
    total_marks: float
    max_marks: int
    percentage: float
    grade: str
    question_results: List[EvaluationResult]
    submitted_at: datetime = datetime.now()