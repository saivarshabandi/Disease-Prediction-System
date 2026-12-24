from flask import Blueprint, jsonify
import json, os

compare_bp = Blueprint('compare', __name__)

@compare_bp.route('/models', methods=['GET'])
def compare_models():
    path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models/model_results.json')
    if not os.path.exists(path):
        return jsonify({'error': 'Models not trained yet. Run train_model.py first.'}), 404
    with open(path) as f:
        data = json.load(f)
    return jsonify(data)
