import os
import json
import uuid
import requests
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def generate_exam(topic, qtype, bloom, num):
    prompt = f"""Generate {num} multiple choice questions about "{topic}".
Return ONLY a JSON array. No explanation. No markdown. No code blocks. Just raw JSON.
Format exactly like this:
[
  {{
    "question": "question text here",
    "options": {{"A": "option1", "B": "option2", "C": "option3", "D": "option4"}},
    "correct_answer": "A"
  }}
]"""

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-lite:generateContent?key={GEMINI_API_KEY}"

    payload = {
        "contents": [{"parts": [{"text": prompt}]}]
    }

    try:
        response = requests.post(url, json=payload, timeout=30)
        data = response.json()

        if response.status_code != 200:
            raise Exception(data.get("error", {}).get("message", "API Error"))

        text = data["candidates"][0]["content"]["parts"][0]["text"]
        # Clean any markdown formatting
        text = text.strip()
        if text.startswith("```"):
            text = text.split("```")[1]
            if text.startswith("json"):
                text = text[4:]
        text = text.strip()

        questions = json.loads(text)

        return {
            "exam_id": str(uuid.uuid4()),
            "total_questions": len(questions),
            "questions": questions
        }

    except Exception as e:
        raise Exception(f"Question generation failed: {str(e)}")
def generate_questions(topic, qtype, bloom, num):
    return generate_exam(topic, qtype, bloom, num)

def generate_questions(topic, qtype, bloom, num):
    return generate_exam(topic, qtype, bloom, num)
