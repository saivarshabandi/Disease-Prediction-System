import React, { useState } from 'react';
import PatientForm from './components/PatientForm';
import PredictionResult from './components/PredictionResult';
import ModelComparison from './components/ModelComparison';

export default function App() {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [activeTab, setActiveTab] = useState('predict');

  const handlePredict = async (formData) => {
    setLoading(true); setError('');
    try {
      const res = await fetch('/api/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(formData)
      });
      const data = await res.json();
      if (data.error) throw new Error(data.error);
      setResult(data);
    } catch (e) { setError(e.message); }
    finally { setLoading(false); }
  };

  return (
    <div className="app">
      <header>
        <h1>❤️ Heart Disease Prediction</h1>
        <p>Student demo trained on synthetic data. Not medical advice.</p>
      </header>
      <nav>
        <button className={activeTab === 'predict' ? 'active' : ''} onClick={() => setActiveTab('predict')}>Predict</button>
        <button className={activeTab === 'models' ? 'active' : ''} onClick={() => setActiveTab('models')}>Model Comparison</button>
      </nav>
      {activeTab === 'predict' && (
        <div className="predict-section">
          <PatientForm onSubmit={handlePredict} loading={loading} />
          {error && <div className="error">⚠️ {error}</div>}
          {result && <PredictionResult result={result} />}
        </div>
      )}
      {activeTab === 'models' && <ModelComparison />}
    </div>
  );
}
