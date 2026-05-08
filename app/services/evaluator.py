from sentence_transformers import SentenceTransformer, util

st_model = None


def get_st_model():
    global st_model
    if st_model is None:
        st_model = SentenceTransformer("all-MiniLM-L6-v2")
    return st_model


def calculate_grade(score: float) -> str:
    if score >= 0.9:
        return "A"
    elif score >= 0.8:
        return "B"
    elif score >= 0.7:
        return "C"
    elif score >= 0.6:
        return "D"
    else:
        return "F"


def evaluate_short_answer(student_answer: str, model_answer: str) -> dict:
    student_answer = (student_answer or "").strip()
    model_answer = (model_answer or "").strip()

    if not student_answer or not model_answer:
        return {"score": 0.0, "grade": "F", "feedback": "Missing student answer or model answer."}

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
    student_answer = (student_answer or "").strip().lower()
    correct_answer = (correct_answer or "").strip().lower()

    is_correct = student_answer == correct_answer
    return {
        "score": 1.0 if is_correct else 0.0,
        "grade": "A" if is_correct else "F",
        "feedback": "Correct" if is_correct else f"Incorrect. Correct answer is: {correct_answer.upper()}"
    }


def evaluate_fill_in_blank(student_answer: str, correct_answer: str) -> dict:
    student_answer = (student_answer or "").strip()
    correct_answer = (correct_answer or "").strip()

    if not student_answer or not correct_answer:
        return {"score": 0.0, "grade": "F", "feedback": "Missing student answer or correct answer."}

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

    qtype = (qtype or "").lower()

    if qtype == "mcq":
        return evaluate_mcq(student_answer, correct_answer)
    elif qtype in ["fill-in-blank", "fill", "fib", "fill_in_blank"]:
        return evaluate_fill_in_blank(student_answer, correct_answer)
    else:
        return evaluate_short_answer(student_answer, correct_answer)


def evaluate_exam_answers(submissions: list) -> dict:
    results = []
    total_score = 0.0

    for index, item in enumerate(submissions, start=1):
        qtype = item.get("qtype", "short")
        student_answer = item.get("student_answer", "")
        correct_answer = item.get("correct_answer", "")

        result = evaluate_answer(qtype, student_answer, correct_answer)
        results.append({
            "question_number": index,
            "question_id": item.get("question_id"),
            "qtype": qtype,
            "student_answer": student_answer,
            "correct_answer": correct_answer,
            "score": result["score"],
            "grade": result["grade"],
            "feedback": result["feedback"]
        })
        total_score += result["score"]

    count = len(results)
    average_score = round(total_score / count, 2) if count else 0.0

    return {
    "success": True,
    "total_questions": count,
    "attempted_questions": count,
    "total_score": round(total_score, 2),
    "average_score": average_score,
    "grade": calculate_grade(average_score) if count else "F",
    "summary": {
        "message": "Evaluation completed successfully",
        "performance": "Excellent" if average_score >= 0.8 else "Good" if average_score >= 0.6 else "Needs improvement"
    },
    "results": results
}