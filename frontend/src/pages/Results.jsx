import { useLocation, useNavigate, Navigate } from 'react-router-dom';
import { RotateCcw, Award, Check, X } from 'lucide-react';

function Results() {
  const location = useLocation();
  const navigate = useNavigate();
  
  if (!location.state) {
    return <Navigate to="/" replace />;
  }
  
  const { results, studentName, topic, questions, studentAnswers } = location.state;

  return (
    <div className="fade-in w-full" style={{ maxWidth: '800px', margin: '0 auto' }}>
      <div className="text-center mb-8">
        <h2 style={{ fontSize: '2rem', marginBottom: '0.5rem' }}>Evaluation Complete</h2>
        <p style={{ color: 'var(--text-dim)' }}>
          Domain: <strong style={{ color: 'var(--text-main)' }}>{topic}</strong> | 
          Subject: <strong style={{ color: 'var(--text-main)' }}>{studentName}</strong>
        </p>
      </div>

      <div className="score-card">
        <Award size={48} color="var(--accent-gold)" style={{ marginBottom: '1rem' }} />
        <h3 style={{ color: 'var(--text-main)', fontSize: '1.2rem', textTransform: 'uppercase', letterSpacing: '2px' }}>
          Neural Resonance Score
        </h3>
        <div className="score-value">
          {results.percentage}%
        </div>
        <div className="grade-badge">
          Class {results.grade}
        </div>
        <p className="mt-4" style={{ color: 'var(--text-dim)', fontFamily: 'var(--font-mono)' }}>
          {results.total_score} / {results.max_score} Successful Extractions
        </p>
      </div>

      <h3 className="mb-4" style={{ fontSize: '1.5rem', borderBottom: '1px solid var(--surface-border)', paddingBottom: '0.5rem' }}>
        Detailed Telemetry
      </h3>

      {questions.map((q, idx) => {
        const sAnswer = studentAnswers[idx];
        const isCorrect = results.feedback[idx].correct;
        
        return (
          <div key={idx} className={`result-item ${isCorrect ? 'correct' : 'incorrect'}`}>
            <div style={{ display: 'flex', gap: '1rem', alignItems: 'flex-start' }}>
              <div className={`status-icon ${isCorrect ? 'correct' : 'incorrect'}`} style={{ flexShrink: 0 }}>
                {isCorrect ? <Check size={14} /> : <X size={14} />}
              </div>
              <div style={{ flex: 1 }}>
                <p style={{ fontSize: '1.1rem', marginBottom: '1rem', lineHeight: '1.5' }}>
                  {q.question}
                </p>
                
                <div className="result-meta">
                  <div style={{ marginBottom: '0.5rem' }}>
                    <span style={{ color: 'var(--text-dim)', fontSize: '0.85rem', textTransform: 'uppercase' }}>Subject Response:</span>
                    <div style={{ color: isCorrect ? 'var(--success)' : 'var(--danger)', marginTop: '0.2rem' }}>
                      <strong style={{ fontFamily: 'var(--font-mono)' }}>{sAnswer}</strong> - {q.options[sAnswer]}
                    </div>
                  </div>
                  
                  {!isCorrect && (
                    <div style={{ marginTop: '1rem' }}>
                      <span style={{ color: 'var(--text-dim)', fontSize: '0.85rem', textTransform: 'uppercase' }}>Expected Pattern:</span>
                      <div style={{ color: 'var(--success)', marginTop: '0.2rem' }}>
                        <strong style={{ fontFamily: 'var(--font-mono)' }}>{q.correct_answer}</strong> - {q.options[q.correct_answer]}
                      </div>
                    </div>
                  )}
                </div>
              </div>
            </div>
          </div>
        );
      })}

      <div className="text-center mt-8">
        <button className="btn" onClick={() => navigate('/exam')} style={{ padding: '1rem 2rem' }}>
          <RotateCcw size={18} /> Initiate New Sequence
        </button>
      </div>
    </div>
  );
}

export default Results;
