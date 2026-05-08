# grade_report.py
from app.services.question_generator import generate_exam
from app.services.evaluator import evaluate_exam_answers
from datetime import datetime
import json

class GradeReport:
    def __init__(self, student_name, exam_topic, num_questions):
        self.student_name = student_name
        self.exam_topic = exam_topic
        self.num_questions = num_questions
        self.exam = None
        self.answers = {}
        self.results = None
        self.date = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    def conduct_exam(self):
        """Generate and take exam"""
        self.exam = generate_exam(self.exam_topic, "MCQ", "understand", self.num_questions)
        
        print(f"\n📋 Exam for {self.student_name}")
        print("="*50)
        
        # Show questions and get answers
        for i, q in enumerate(self.exam['questions']):
            print(f"\nQ{i+1}: {q['question']}")
            for l, t in q['options'].items():
                print(f"  {l}. {t}")
            
            ans = input(f"Your answer: ").strip().upper()
            while ans not in ['A','B','C','D']:
                ans = input("Enter A,B,C,D: ").strip().upper()
            self.answers[str(i)] = ans
        
        # Evaluate
        self.results = evaluate_exam_answers(self.exam, self.answers)
    
    def generate_report(self):
        """Generate formatted report"""
        if not self.results:
            return "No results to report"
        
        report = []
        report.append("\n" + "="*60)
        report.append("GRADE REPORT")
        report.append("="*60)
        report.append(f"Student: {self.student_name}")
        report.append(f"Date: {self.date}")
        report.append(f"Exam: {self.exam_topic}")
        report.append(f"Total Questions: {self.num_questions}")
        report.append("-"*60)
        
        for i, fb in enumerate(self.results['feedback']):
            status = "✓" if fb.get('correct', fb['score'] >= 7) else "✗"
            report.append(f"Q{i+1}: {fb['score']}/10 {status}")
        
        report.append("-"*60)
        report.append(f"TOTAL SCORE: {self.results['total_score']}/{self.results['max_score']}")
        report.append(f"PERCENTAGE: {self.results['percentage']}%")
        report.append(f"GRADE: {self.results['grade']}")
        report.append("="*60)
        
        return "\n".join(report)
    
    def save_report(self, filename=None):
        """Save report to file"""
        if not filename:
            filename = f"grade_{self.student_name}_{self.date.replace(' ','_').replace(':','')}.txt"
        
        report = self.generate_report()
        with open(filename, "w") as f:
            f.write(report)
        
        print(f"\n📁 Report saved to {filename}")

# Run the grade report system
if __name__ == "__main__":
    print("🎓 GRADE REPORT GENERATOR")
    print("="*50)
    
    name = input("Student Name: ").strip()
    topic = input("Topic: ").strip() or "operating system"
    num = int(input("Number of questions: ").strip() or "3")
    
    report = GradeReport(name, topic, num)
    report.conduct_exam()
    print(report.generate_report())
    
    save = input("\nSave report? (y/n): ").strip().lower()
    if save == 'y':
        report.save_report()