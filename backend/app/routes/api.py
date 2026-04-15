from flask import Blueprint, jsonify, request

api = Blueprint('api', __name__)

@api.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

@api.route('/data', methods=['POST'])
def get_data():
    data = request.json
    # Process the data as needed
    return jsonify({"received": data}), 200

@api.route('/data/<int:item_id>', methods=['GET'])
def get_item(item_id):
    # Fetch the item from the database or service
    item = {"id": item_id, "name": "Sample Item"}  # Example item
    return jsonify(item), 200

@api.route('/data/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    # Logic to delete the item
    return jsonify({"message": "Item deleted"}), 204