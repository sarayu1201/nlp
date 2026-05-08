import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { api } from '../api';
import { Database, Zap, ArrowRight } from 'lucide-react';

function Exam() {
  const navigate = useNavigate();
  const [step, setStep] = useState(1);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const [setupData, setSetupData] = useState({
    studentName: '',
    topic: '',
    num: 5
  });

  const [examData, setExamData] = useState(null);
  const [answers, setAnswers] = useState({});

  const handleSetupChange = (e) => {
    setSetupData({ ...setupData, [e.target.name]: e.target.value });
  };

  const handleGenerate = async (e) => {
    e.preventDefault();

    if (!setupData.studentName || !setupData.topic) {
      setError('Name and Topic are required parameters.');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const response = await api.generateExam(setupData.topic, Number(setupData.num));
      setExamData(response);
      setAnswers({});
      setStep(2);
    } catch (err) {
      setError(err.response?.data?.detail || 'Connection to neural matrix failed.');
    } finally {
      setLoading(false);
    }
  };

  const handleSelectOption = (qIndex, optionKey) => {
    setAnswers((prev) => ({
      ...prev,
      [qIndex]: optionKey
    }));
  };

  const handleSubmitExam = async () => {
    setLoading(true);
    setError(null);

    try {
      const questionsArray = examData?.questions || examData?.exam_data || [];

      const submissions = questionsArray.map((q, i) => ({
        question_id: q.id || q.question_id || i + 1,
        qtype: 'mcq',
        student_answer: answers[i] || '',
        correct_answer: q.correct_answer || ''
      }));

      const results = await api.submitExam(
        examData?.exam_id || `EXAM-${Math.floor(Math.random() * 10000)}`,
        setupData.studentName,
        submissions
      );

      navigate('/results', {
        state: {
          results,
          studentName: setupData.studentName,
          topic: setupData.topic,
          questions: questionsArray,
          studentAnswers: answers
        }
      });
    } catch (err) {
      setError(err.response?.data?.detail || 'Evaluation failed. Data stream corrupted.');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="fade-in">
        <div className="loader-container">
          <div className="cyber-spinner"></div>
          <p>{step === 1 ? 'Synthesizing knowledge nodes...' : 'Evaluating cognitive patterns...'}</p>
        </div>
      </div>
    );
  }

  const questionsArray = examData?.questions || examData?.exam_data || [];
  const totalQuestions = examData?.total_questions || questionsArray.length;

  return (
    <div className="fade-in w-full">
      {error && (
        <div
          className="mb-8"
          style={{
            padding: '1rem',
            background: 'rgba(255, 69, 69, 0.1)',
            border: '1px solid var(--danger)',
            color: 'var(--danger)',
            borderRadius: '8px'
          }}
        >
          {error}
        </div>
      )}

      {step === 1 && (
        <div className="card" style={{ maxWidth: '600px', margin: '0 auto' }}>
          <div className="text-center mb-8">
            <Database size={32} color="var(--accent-gold)" className="mb-4" />
            <h2>Parameter Configuration</h2>
          </div>

          <form onSubmit={handleGenerate}>
            <div className="form-group">
              <label>Subject Identification (Name)</label>
              <input
                type="text"
                name="studentName"
                value={setupData.studentName}
                onChange={handleSetupChange}
                placeholder="Enter designation..."
              />
            </div>

            <div className="form-group">
              <label>Target Knowledge Domain (Topic)</label>
              <input
                type="text"
                name="topic"
                value={setupData.topic}
                onChange={handleSetupChange}
                placeholder="e.g. Quantum Physics, Roman Empire..."
              />
            </div>

            <div className="form-group">
              <label>Sequence Length (Num Questions)</label>
              <input
                type="number"
                name="num"
                min="1"
                max="20"
                value={setupData.num}
                onChange={handleSetupChange}
              />
            </div>

            <button type="submit" className="btn btn-primary w-full mt-4">
              <Zap size={18} /> Generate Matrix
            </button>
          </form>
        </div>
      )}

      {step === 2 && examData && (
        <div style={{ maxWidth: '800px', margin: '0 auto' }}>
          <div className="progress-container">
            <div>
              <h2 style={{ fontSize: '1.5rem', marginBottom: '0.2rem' }}>{setupData.topic}</h2>
              <span>Subject: {setupData.studentName}</span>
            </div>
            <div style={{ textAlign: 'right' }}>
              <div
                style={{
                  color: 'var(--accent-cyan)',
                  fontSize: '1.2rem',
                  fontWeight: 'bold'
                }}
              >
                {Object.keys(answers).length} / {totalQuestions}
              </div>
              <span>Nodes Secured</span>
            </div>
          </div>

          {questionsArray.map((q, qIndex) => (
            <div key={q.id || q.question_id || qIndex} className="card mb-8">
              <h3
                style={{
                  color: 'var(--text-main)',
                  fontSize: '1.2rem',
                  lineHeight: '1.6',
                  marginBottom: '1rem'
                }}
              >
                <span style={{ color: 'var(--accent-gold)', marginRight: '0.5rem' }}>
                  {qIndex + 1}.
                </span>
                {q.question}
              </h3>

              <div className="options-grid">
                {Object.entries(q.options || {}).map(([key, text]) => (
                  <button
                    type="button"
                    key={key}
                    className={`option-btn ${answers[qIndex] === key ? 'selected' : ''}`}
                    onClick={() => handleSelectOption(qIndex, key)}
                  >
                    <span className="option-letter">{key}</span>
                    <span style={{ flex: 1, textAlign: 'left' }}>{text}</span>
                  </button>
                ))}
              </div>
            </div>
          ))}

          <div className="text-center mt-8 mb-8">
            <button
              className="btn btn-primary"
              style={{ padding: '1rem 3rem' }}
              onClick={handleSubmitExam}
              disabled={Object.keys(answers).length < totalQuestions}
            >
              Submit Evaluation <ArrowRight size={18} />
            </button>

            {Object.keys(answers).length < totalQuestions && (
              <p className="mt-4" style={{ color: 'var(--text-dim)', fontSize: '0.9rem' }}>
                All nodes must be secured prior to submission.
              </p>
            )}
          </div>
        </div>
      )}
    </div>
  );
}

export default Exam; 