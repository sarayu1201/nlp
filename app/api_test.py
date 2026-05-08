# api_test.py
import requests
import json
from app.services.question_generator import generate_exam

# First generate exam locally
exam = generate_exam("operating system", "MCQ", "understand", 3)
print("📝 Exam generated locally")

# Prepare answers
answers = {str(i): "A" for i in range(3)}

# Submit to API
payload = {
    "exam_id": "API_TEST_001",
    "student_id": "API_TESTER",
    "answers": answers
}

print("\n🌐 Sending to API...")
response = requests.post("http://127.0.0.1:8000/evaluate/submit-exam", json=payload)

if response.status_code == 200:
    result = response.json()
    print("\n✅ API Response:")
    print(json.dumps(result, indent=2))
else:
    print(f"\n❌ Error: {response.status_code}")
    print(response.text)