from sentence_transformers import SentenceTransformer, util
import torch

st_model = None

def get_st_model():
    global st_model
    if st_model is None:
        st_model = SentenceTransformer('all-MiniLM-L6-v2')
    return st_model

def calculate_grade(score: float) -> str:
    if score >= 0.9: return 'A'
    elif score >= 0.8: return 'B'
    elif score >= 0.7: return 'C'
    elif score >= 0.6: return 'D'
    else: return 'F'

def evaluate_short_answer(student_answer: str, model_answer: str) -> dict:
    model = get_st_model()
    embeddings1 = model.encode(student_answer, convert_to_tensor=True)
    embeddings2 = model.encode(model_answer, convert_to_tensor=True)
    
    cosine_score = util.cos_sim(embeddings1, embeddings2).item()
    grade = calculate_grade(cosine_score)
    
    return {
        "score": round(cosine_score, 2),
        "grade": grade,
        "feedback": "Excellent match." if cosine_score > 0.8 else "Needs improvement."
    }

def evaluate_mcq(student_answer: str, correct_answer: str) -> dict:
    is_correct = student_answer.strip().lower() == correct_answer.strip().lower()
    return {
        "score": 1.0 if is_correct else 0.0,
        "grade": 'A' if is_correct else 'F',
        "feedback": "Correct" if is_correct else f"Incorrect. Correct answer is: {correct_answer}"
    }

def evaluate_fill_in_blank(student_answer: str, correct_answer: str) -> dict:
    model = get_st_model()
    embeddings1 = model.encode(student_answer, convert_to_tensor=True)
    embeddings2 = model.encode(correct_answer, convert_to_tensor=True)
    
    cosine_score = util.cos_sim(embeddings1, embeddings2).item()
    grade = calculate_grade(cosine_score)
    
    return {
        "score": round(cosine_score, 2),
        "grade": grade,
        "feedback": "Correct" if cosine_score > 0.7 else f"Incorrect. Expected: {correct_answer}"
    }

def evaluate_answer(qtype: str, student_answer: str, correct_answer: str) -> dict:
    if not correct_answer:
        return {"score": 0.0, "grade": "F", "feedback": "No correct answer provided for evaluation"}
        
    if qtype.lower() == "mcq":
        return evaluate_mcq(student_answer, correct_answer)
    elif qtype.lower() in ["fill-in-blank", "fill", "fib", "fill_in_blank"]:
        return evaluate_fill_in_blank(student_answer, correct_answer)
    else:
        return evaluate_short_answer(student_answer, correct_answer)