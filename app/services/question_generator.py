import os
import json
import uuid
import time
import random
import requests
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


def _clean_json_text(text: str) -> str:
    text = (text or "").strip()
    if text.startswith("```"):
        parts = text.split("```")
        if len(parts) >= 2:
            text = parts[1]
            if text.startswith("json"):
                text = text[4:]
    return text.strip()


def _normalize_question(text: str) -> str:
    return " ".join((text or "").lower().split())


def _question_signature(question: dict) -> str:
    q = _normalize_question(question.get("question", ""))
    opts = question.get("options", {})
    joined = " | ".join(sorted([str(v).strip().lower() for v in opts.values()]))
    return f"{q} || {joined}"


def _build_prompt(topic, qtype, bloom, num):
    seed = int(time.time() * 1000) + random.randint(100, 99999)

    return f"""
Generate exactly {num} HIGHLY DIFFERENT questions for the topic "{topic}".
Question type: {qtype}
Bloom's taxonomy level: {bloom}
Random seed: {seed}

STRICT REQUIREMENTS:
1. Every question must test a DIFFERENT idea, subtopic, use-case, example, scenario, or misconception from the topic.
2. Do NOT repeat the same wording pattern.
3. Do NOT generate the same question in paraphrased form.
4. For MCQ, each question must have 4 options:
   - 1 correct answer
   - 3 unique distractors specific to that question
5. Wrong options must NOT be the same across all questions.
6. Do NOT use generic placeholders.
7. Do NOT use "All of the above" or "None of the above".
8. Make questions and options concrete, topic-specific, and non-repetitive.
9. Return ONLY valid JSON.
10. Make all questions diverse across:
   - concept
   - application
   - example
   - comparison
   - mistake detection
   - scenario reasoning
   - real-world usage
   - cause/effect
   - identification
   - analysis

Return JSON array exactly in this format:
[
  {{
    "question": "Question text",
    "options": {{
      "A": "Option A",
      "B": "Option B",
      "C": "Option C",
      "D": "Option D"
    }},
    "correct_answer": "A"
  }}
]
""".strip()


def _validate_mcq(question: dict) -> bool:
    if not isinstance(question, dict):
        return False

    qtext = (question.get("question") or "").strip()
    options = question.get("options")
    correct = (question.get("correct_answer") or "").strip()

    if not qtext or not isinstance(options, dict) or len(options) != 4:
        return False

    required = {"A", "B", "C", "D"}
    if set(options.keys()) != required:
        return False

    values = [str(v).strip() for v in options.values()]
    if any(not v for v in values):
        return False

    if len(set(v.lower() for v in values)) != 4:
        return False

    if correct not in required:
        return False

    if options[correct].strip() not in values:
        return False

    return True


def _dedupe_questions(questions: list, num: int) -> list:
    unique = []
    seen = set()

    for q in questions:
        if not _validate_mcq(q):
            continue

        sig = _question_signature(q)
        if sig in seen:
            continue

        seen.add(sig)
        unique.append(q)

        if len(unique) == num:
            break

    return unique


def _generate_with_gemini(topic, qtype, bloom, num):
    if not GEMINI_API_KEY:
        raise Exception("GEMINI_API_KEY is not configured")

    prompt = _build_prompt(topic, qtype, bloom, num)
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-lite:generateContent?key={GEMINI_API_KEY}"
    payload = {
        "contents": [{"parts": [{"text": prompt}]}]
    }

    response = requests.post(url, json=payload, timeout=40)
    data = response.json()

    if response.status_code != 200:
        raise Exception(data.get("error", {}).get("message", "API Error"))

    text = data["candidates"][0]["content"]["parts"][0]["text"]
    text = _clean_json_text(text)
    questions = json.loads(text)

    if not isinstance(questions, list):
        raise Exception("Invalid response format from Gemini")

    return _dedupe_questions(questions, num)


def _fallback_question_bank(topic):
    t = topic.strip()

    return [
        {
            "question": f"What best defines {t}?",
            "answer": f"The core concept and meaning of {t}",
            "distractors": [
                f"An unrelated idea often confused with {t}",
                f"A narrow example that does not fully define {t}",
                f"A wrong explanation of how {t} works"
            ]
        },
        {
            "question": f"Which example is the best application of {t}?",
            "answer": f"A real-world use case that correctly applies {t}",
            "distractors": [
                f"A case where {t} is incorrectly used",
                f"A theoretical idea with no real application to {t}",
                f"A different concept mistaken as {t}"
            ]
        },
        {
            "question": f"Which statement correctly compares {t} with a related concept?",
            "answer": f"It highlights the correct difference between {t} and a similar concept",
            "distractors": [
                f"It says both are always the same",
                f"It gives an unrelated comparison",
                f"It confuses features of {t} with another concept"
            ]
        },
        {
            "question": f"In a scenario-based problem, when would {t} be most useful?",
            "answer": f"When the situation specifically requires {t}",
            "distractors": [
                f"When a completely different method is needed",
                f"When {t} has no relevance to the situation",
                f"When the problem should be ignored instead of solved"
            ]
        },
        {
            "question": f"Which is a common misconception about {t}?",
            "answer": f"A popular but incorrect belief about {t}",
            "distractors": [
                f"A correct foundational principle of {t}",
                f"A valid benefit of using {t}",
                f"A standard example showing {t} in practice"
            ]
        },
        {
            "question": f"What is the most likely outcome of using {t} correctly?",
            "answer": f"The expected beneficial result of proper use of {t}",
            "distractors": [
                f"A random effect unrelated to {t}",
                f"A result that happens only when {t} is misused",
                f"A contradiction of the normal purpose of {t}"
            ]
        },
        {
            "question": f"Which problem can be solved effectively using {t}?",
            "answer": f"A problem that directly matches the strengths of {t}",
            "distractors": [
                f"A problem unrelated to the purpose of {t}",
                f"A case where {t} creates more confusion than help",
                f"A task requiring an entirely different approach"
            ]
        },
        {
            "question": f"Which statement shows correct analytical understanding of {t}?",
            "answer": f"It explains why and how {t} works in context",
            "distractors": [
                f"It memorizes a term without understanding",
                f"It gives an incorrect cause-and-effect relationship",
                f"It makes a broad unsupported claim about {t}"
            ]
        },
        {
            "question": f"How can {t} be identified in practice?",
            "answer": f"By recognizing the correct characteristics of {t}",
            "distractors": [
                f"By looking for features unrelated to {t}",
                f"By assuming every similar case is {t}",
                f"By ignoring the defining traits of {t}"
            ]
        },
        {
            "question": f"Why is {t} important in real-world contexts?",
            "answer": f"Because it provides meaningful practical value in suitable situations",
            "distractors": [
                f"Because it replaces every other concept completely",
                f"Because it has no limitations at all",
                f"Because it is only useful as a memorized definition"
            ]
        }
    ]


def _build_mcq_from_bank(item):
    options = [item["answer"], *item["distractors"]]
    random.shuffle(options)

    option_map = {
        "A": options[0],
        "B": options[1],
        "C": options[2],
        "D": options[3],
    }

    correct_answer = next(k for k, v in option_map.items() if v == item["answer"])

    return {
        "question": item["question"],
        "options": option_map,
        "correct_answer": correct_answer
    }


def _generate_local_fallback(topic, qtype, bloom, num):
    bank = _fallback_question_bank(topic)
    random.shuffle(bank)

    selected = bank[:num]
    return [_build_mcq_from_bank(item) for item in selected]


def generate_exam(topic, qtype, bloom, num):
    num = int(num)

    try:
        questions = _generate_with_gemini(topic, qtype, bloom, num)

        if len(questions) < num:
            fallback = _generate_local_fallback(topic, qtype, bloom, num * 2)
            combined = questions + fallback
            questions = _dedupe_questions(combined, num)

        if len(questions) < num:
            raise Exception("Could not generate enough unique questions")

    except Exception as e:
        message = str(e).lower()
        if "quota" in message or "429" in message or "rate" in message or "api" in message:
            questions = _generate_local_fallback(topic, qtype, bloom, num)
        else:
            raise Exception(f"Question generation failed: {str(e)}")

    return {
        "exam_id": str(uuid.uuid4()),
        "total_questions": len(questions),
        "questions": questions
    }


def generate_questions(topic, qtype, bloom, num):
    return generate_exam(topic, qtype, bloom, num)