from flask import Blueprint, request, jsonify
from backend.ai.model import AIModel

ai_service = Blueprint('ai_service', __name__)
model = AIModel()

@ai_service.route('/api/ai/predict', methods=['POST'])
def predict():
    data = request.json
    if not data or 'input' not in data:
        return jsonify({'error': 'Invalid input'}), 400
    
    input_data = data['input']
    prediction = model.predict(input_data)
    
    return jsonify({'prediction': prediction})