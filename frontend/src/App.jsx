import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Home from './pages/Home';
import Exam from './pages/Exam';
import Results from './pages/Results';
import { BookOpen } from 'lucide-react';

function App() {
  return (
    <Router>
      <div className="app-container">
        <header>
          <div className="header-brand">
            <BookOpen className="header-icon" />
            <h1>Ars Academica</h1>
          </div>
          <p className="subtitle">AI-Powered Examination Synthesis</p>
        </header>
        
        <main>
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/exam" element={<Exam />} />
            <Route path="/results" element={<Results />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;
