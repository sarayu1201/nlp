import { useLocation, useNavigate, Navigate } from 'react-router-dom';
import { RotateCcw, Award, Check, X } from 'lucide-react';

function Results() {
  const location = useLocation();
  const navigate = useNavigate();

  if (!location.state) {
    return <Navigate to="/" replace />;
  }

  const {
    results,
    studentName,
    topic,
    questions = [],
    studentAnswers = {}
  } = location.state;

  if (!results) {
    return <Navigate to="/" replace />;
  }

  const detailedResults = Array.isArray(results.results) ? results.results : [];
  const percentage = results.average_score ? Math.round(results.average_score * 100) : 0;
  const maxScore = results.total_questions || questions.length || 0;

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
        <h3
          style={{
            color: 'var(--text-main)',
            fontSize: '1.2rem',
            textTransform: 'uppercase',
            letterSpacing: '2px'
          }}
        >
          Neural Resonance Score
        </h3>

        <div className="score-value">{percentage}%</div>

        <div className="grade-badge">
          Class {results.grade || 'F'}
        </div>

        <p className="mt-4" style={{ color: 'var(--text-dim)', fontFamily: 'var(--font-mono)' }}>
          {results.total_score ?? 0} / {maxScore} Successful Extractions
        </p>

        {results.summary?.message && (
          <p className="mt-4" style={{ color: 'var(--text-dim)' }}>
            {results.summary.message}
          </p>
        )}
      </div>

      <h3
        className="mb-4"
        style={{
          fontSize: '1.5rem',
          borderBottom: '1px solid var(--surface-border)',
          paddingBottom: '0.5rem'
        }}
      >
        Detailed Telemetry
      </h3>

      {detailedResults.length === 0 ? (
        <div className="result-item">
          <p>No evaluation details available.</p>
        </div>
      ) : (
        detailedResults.map((item, idx) => {
          const isCorrect = (item.score ?? 0) > 0;
          const fallbackQuestion = questions[idx];
          const selectedAnswer =
            studentAnswers[item.question_id] ??
            studentAnswers[idx] ??
            item.student_answer ??
            'Not Answered';

          return (
            <div key={item.question_id || idx} className={`result-item ${isCorrect ? 'correct' : 'incorrect'}`}>
              <div style={{ display: 'flex', gap: '1rem', alignItems: 'flex-start' }}>
                <div className={`status-icon ${isCorrect ? 'correct' : 'incorrect'}`} style={{ flexShrink: 0 }}>
                  {isCorrect ? <Check size={14} /> : <X size={14} />}
                </div>

                <div style={{ flex: 1 }}>
                  <p style={{ fontSize: '1.1rem', marginBottom: '1rem', lineHeight: '1.5' }}>
                    {fallbackQuestion?.question || `Question ${idx + 1}`}
                  </p>

                  <div className="result-meta">
                    <div style={{ marginBottom: '0.5rem' }}>
                      <span
                        style={{
                          color: 'var(--text-dim)',
                          fontSize: '0.85rem',
                          textTransform: 'uppercase'
                        }}
                      >
                        Subject Response:
                      </span>
                      <div style={{ color: isCorrect ? 'var(--success)' : 'var(--danger)', marginTop: '0.2rem' }}>
                        <strong style={{ fontFamily: 'var(--font-mono)' }}>
                          {selectedAnswer}
                        </strong>
                        {fallbackQuestion?.options?.[selectedAnswer]
                          ? ` - ${fallbackQuestion.options[selectedAnswer]}`
                          : ''}
                      </div>
                    </div>

                    {!isCorrect && (
                      <div style={{ marginTop: '1rem' }}>
                        <span
                          style={{
                            color: 'var(--text-dim)',
                            fontSize: '0.85rem',
                            textTransform: 'uppercase'
                          }}
                        >
                          Expected Pattern:
                        </span>
                        <div style={{ color: 'var(--success)', marginTop: '0.2rem' }}>
                          <strong style={{ fontFamily: 'var(--font-mono)' }}>
                            {item.correct_answer || fallbackQuestion?.correct_answer || 'N/A'}
                          </strong>
                          {fallbackQuestion?.options?.[item.correct_answer || fallbackQuestion?.correct_answer]
                            ? ` - ${fallbackQuestion.options[item.correct_answer || fallbackQuestion?.correct_answer]}`
                            : ''}
                        </div>
                      </div>
                    )}

                    {item.feedback && (
                      <div style={{ marginTop: '1rem', color: 'var(--text-dim)' }}>
                        <strong>Feedback:</strong> {item.feedback}
                      </div>
                    )}
                  </div>
                </div>
              </div>
            </div>
          );
        })
      )}

      <div className="text-center mt-8">
        <button className="btn" onClick={() => navigate('/exam')} style={{ padding: '1rem 2rem' }}>
          <RotateCcw size={18} /> Initiate New Sequence
        </button>
      </div>
    </div>
  );
}

export default Results;