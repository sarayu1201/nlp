import { useNavigate } from 'react-router-dom';
import { ArrowRight, Terminal } from 'lucide-react';

function Home() {
  const navigate = useNavigate();

  return (
    <div className="fade-in" style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', marginTop: '4rem' }}>
      <div className="card text-center" style={{ maxWidth: '600px' }}>
        <Terminal size={48} color="var(--accent-cyan)" style={{ marginBottom: '1.5rem' }} />
        <h2 style={{ fontSize: '2rem', marginBottom: '1rem' }}>Initiate Protocol</h2>
        <p style={{ color: 'var(--text-dim)', marginBottom: '2rem', lineHeight: '1.8' }}>
          Welcome to the neural examination matrix. Ars Academica generates 
          adaptive assessments using advanced synthesis models. Prepare your mind.
        </p>
        
        <button 
          className="btn btn-primary" 
          style={{ padding: '1rem 3rem', fontSize: '1rem' }}
          onClick={() => navigate('/exam')}
        >
          Start Exam <ArrowRight size={18} style={{ marginLeft: '0.5rem' }} />
        </button>
      </div>
    </div>
  );
}

export default Home;
