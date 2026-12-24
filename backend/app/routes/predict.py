from flask import Blueprint, request, jsonify
import joblib
import numpy as np
import os

predict_bp = Blueprint('predict', __name__)

# Load model artifacts
BASE = os.path.dirname(os.path.dirname(__file__))
model   = joblib.load(os.path.join(BASE, 'models/best_model.pkl'))
scaler  = joblib.load(os.path.join(BASE, 'models/scaler.pkl'))
features = joblib.load(os.path.join(BASE, 'models/feature_names.pkl'))

FEATURE_RANGES = {
    'age': (29, 77), 'trestbps': (94, 200), 'chol': (126, 564),
    'thalach': (71, 202), 'oldpeak': (0, 6.2)
}

@predict_bp.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No input data'}), 400

    missing = [f for f in features if f not in data]
    if missing:
        return jsonify({'error': f'Missing features: {missing}'}), 400

    try:
        X = np.array([[data[f] for f in features]])
        X_scaled = scaler.transform(X)
        prediction = int(model.predict(X_scaled)[0])
        probability = float(model.predict_proba(X_scaled)[0][1])

        return jsonify({
            'prediction': prediction,
            'probability': round(probability, 4),
            'label': 'Heart Disease Detected' if prediction == 1 else 'No Heart Disease',
            'confidence': 'High' if abs(probability - 0.5) > 0.3 else 'Medium' if abs(probability - 0.5) > 0.15 else 'Low'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500
