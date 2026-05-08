# quick_test.py
from app.services.question_generator import generate_exam
from app.services.evaluator import evaluate_exam_answers
import json

print("🔧 QUICK TEST - GENERATE AND EVALUATE")
print("="*50)

# Generate exam
exam = generate_exam("operating system", "MCQ", "understand", 3)
print(f"\n📝 Generated {exam['total_questions']} questions")

# Show questions
for i, q in enumerate(exam['questions']):
    print(f"\nQ{i}: {q['question']}")
    for l, t in q['options'].items():
        print(f"  {l}. {t}")

# Sample answers (all A)
answers = {str(i): "A" for i in range(3)}
print(f"\n📤 Answers: {answers}")

# Evaluate
results = evaluate_exam_answers(exam, answers)
print(f"\n📊 Results:")
print(f"  Score: {results['total_score']}/{results['max_score']}")
print(f"  Percentage: {results['percentage']}%")
print(f"  Grade: {results['grade']}")

# Save to file
with open("quick_test_results.json", "w") as f:
    json.dump({"exam": exam, "answers": answers, "results": results}, f, indent=2)
print("\n📁 Results saved to quick_test_results.json")