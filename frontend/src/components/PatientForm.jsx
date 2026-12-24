import React, { useState } from 'react';

const FIELDS = [
  { name: 'age', label: 'Age', type: 'number', min: 1, max: 120, default: 55 },
  { name: 'sex', label: 'Sex (0=F, 1=M)', type: 'number', min: 0, max: 1, default: 1 },
  { name: 'cp', label: 'Chest Pain Type (0-3)', type: 'number', min: 0, max: 3, default: 2 },
  { name: 'trestbps', label: 'Resting BP (mm Hg)', type: 'number', min: 50, max: 250, default: 130 },
  { name: 'chol', label: 'Cholesterol (mg/dl)', type: 'number', min: 100, max: 600, default: 246 },
  { name: 'fbs', label: 'Fasting BS > 120 (0/1)', type: 'number', min: 0, max: 1, default: 0 },
  { name: 'restecg', label: 'Rest ECG Result (0-2)', type: 'number', min: 0, max: 2, default: 1 },
  { name: 'thalach', label: 'Max Heart Rate', type: 'number', min: 50, max: 250, default: 150 },
  { name: 'exang', label: 'Exercise Angina (0/1)', type: 'number', min: 0, max: 1, default: 0 },
  { name: 'oldpeak', label: 'ST Depression', type: 'number', step: '0.1', min: 0, max: 10, default: 1.0 },
  { name: 'slope', label: 'ST Slope (0-2)', type: 'number', min: 0, max: 2, default: 1 },
  { name: 'ca', label: 'Major Vessels (0-3)', type: 'number', min: 0, max: 3, default: 0 },
  { name: 'thal', label: 'Thal (0=Normal, 1=Fixed, 2=Reversible)', type: 'number', min: 0, max: 2, default: 1 },
];

export default function PatientForm({ onSubmit, loading }) {
  const [form, setForm] = useState(Object.fromEntries(FIELDS.map(f => [f.name, f.default])));

  const handleChange = (e) => setForm(prev => ({ ...prev, [e.target.name]: parseFloat(e.target.value) }));
  const handleSubmit = () => onSubmit(form);

  return (
    <div className="patient-form">
      <h2>Patient Data</h2>
      <div className="form-grid">
        {FIELDS.map(f => (
          <label key={f.name}>
            {f.label}
            <input type={f.type} name={f.name} value={form[f.name]} min={f.min} max={f.max} step={f.step || '1'} onChange={handleChange} />
          </label>
        ))}
      </div>
      <button onClick={handleSubmit} disabled={loading} className="predict-btn">
        {loading ? 'Analyzing...' : '🔍 Predict Disease Risk'}
      </button>
    </div>
  );
}
