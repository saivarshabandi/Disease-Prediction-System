import React, { useEffect, useState } from 'react';
export default function ModelComparison() {
  const [data, setData] = useState(null);
  useEffect(() => { fetch('/api/models').then(r => r.json()).then(setData).catch(() => {}); }, []);
  if (!data) return <p style={{padding:'24px'}}>Loading model metrics... (run train_model.py first)</p>;
  const models = Object.entries(data.results);
  return (
    <div className="model-comparison">
      <h2>Model Comparison</h2>
      <p>Best Model: <strong>{data.best_model}</strong></p>
      <table>
        <thead><tr><th>Model</th><th>Accuracy</th><th>F1 Score</th><th>ROC-AUC</th></tr></thead>
        <tbody>
          {models.map(([name, m]) => (
            <tr key={name} className={name === data.best_model ? 'best' : ''}>
              <td>{name.replace(/_/g, ' ')}</td>
              <td>{(m.accuracy * 100).toFixed(1)}%</td>
              <td>{m.f1.toFixed(3)}</td>
              <td>{m.roc_auc.toFixed(3)}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
