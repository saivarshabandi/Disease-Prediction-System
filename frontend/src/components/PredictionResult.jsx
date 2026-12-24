import React from 'react';
export default function PredictionResult({ result }) {
  const { prediction, probability, label, confidence } = result;
  const pct = Math.round(probability * 100);
  return (
    <div className={`result ${prediction === 1 ? 'danger' : 'safe'}`}>
      <div className="result-icon">{prediction === 1 ? '⚠️' : '✅'}</div>
      <h2>{label}</h2>
      <div className="probability-bar">
        <div className="bar-fill" style={{ width: `${pct}%`, background: prediction === 1 ? '#ff3b30' : '#30d158' }} />
      </div>
      <p>Risk Probability: <strong>{pct}%</strong></p>
      <p>Confidence: <span className={`badge ${confidence.toLowerCase()}`}>{confidence}</span></p>
      {prediction === 1 && <p className="advice">This is a demo result, not a diagnosis.</p>}
    </div>
  );
}
