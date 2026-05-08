from fastapi import APIRouter, Query, HTTPException
from app.services.question_generator import generate_questions

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.get("/generate_exam")
def generate_exam(
    topic: str = Query(..., description="Topic of the exam"),
    qtype: str = Query(..., pattern="^(mcq|short|fill-in-blank)$", description="Type of questions (mcq, short, fill-in-blank)"),
    bloom: str = Query(..., pattern="^(remembering|understand|understanding|applying|analyzing|evaluating|creating)$", description="Bloom's taxonomy level"),
    num: int = Query(..., ge=1, le=20, description="Number of questions to generate")
):
    try:
        return generate_questions(topic, qtype, bloom, num)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))