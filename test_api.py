import sys
import subprocess

# Install test dependencies if needed
try:
    import httpx
except ImportError:
    print("Installing httpx...")
    subprocess.run([sys.executable, "-m", "pip", "install", "httpx==0.27.0"])

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_generate_exam():
    print("Testing /admin/generate_exam...")
    response = client.get("/admin/generate_exam", params={
        "topic": "Python programming",
        "qtype": "mcq",
        "bloom": "remembering",
        "num": 1
    })
    print("Generate Exam Response Status:", response.status_code)
    if response.status_code == 200:
        print("Response OK.")
    else:
        print("Response body:", response.text)

def test_submit_exam():
    print("Testing /evaluate/submit-exam...")
    payload = {
        "exam_id": "exam_123",
        "student_id": "stud_456",
        "answers": [
            {
                "question_type": "mcq",
                "student_answer": "print('hello')",
                "correct_answer": "print('hello')"
            }
        ]
    }
    response = client.post("/evaluate/submit-exam", json=payload)
    print("Submit Exam Response Status:", response.status_code)
    if response.status_code == 200:
        print("Response OK.")
    else:
        print("Response body:", response.text)

if __name__ == "__main__":
    test_generate_exam()
    test_submit_exam()
    print("Tests executed.")
