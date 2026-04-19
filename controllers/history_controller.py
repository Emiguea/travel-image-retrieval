from flask import request, jsonify
from services.history_service import HistoryService
from exceptions import DatabaseError, BusinessError

history_service = HistoryService()

def get_history():
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        history = history_service.get_history(page, per_page)
        return jsonify(history)
    except DatabaseError as e:
        return jsonify({'error_type': 'database', 'error': e.message}), 500
    except Exception as e:
        return jsonify({'error_type': 'unknown', 'error': str(e)}), 500

def get_history_detail(history_id):
    try:
        history = history_service.get_history_by_id(history_id)
        if not history:
            return jsonify({'error_type': 'business', 'error': 'History not found'}), 404
        return jsonify(history)
    except DatabaseError as e:
        return jsonify({'error_type': 'database', 'error': e.message}), 500
    except Exception as e:
        return jsonify({'error_type': 'unknown', 'error': str(e)}), 500

def add_history():
    try:
        data = request.get_json()
        history_id = history_service.add_history(data)
        return jsonify({'history_id': history_id}), 201
    except BusinessError as e:
        return jsonify({'error_type': 'business', 'error': e.message}), 400
    except DatabaseError as e:
        return jsonify({'error_type': 'database', 'error': e.message}), 500
    except Exception as e:
        return jsonify({'error_type': 'unknown', 'error': str(e)}), 500

def delete_history(history_id):
    try:
        success = history_service.delete_history(history_id)
        if not success:
            return jsonify({'error_type': 'business', 'error': 'History not found'}), 404
        return jsonify({'message': 'History deleted successfully'}), 200
    except BusinessError as e:
        return jsonify({'error_type': 'business', 'error': e.message}), 400
    except DatabaseError as e:
        return jsonify({'error_type': 'database', 'error': e.message}), 500
    except Exception as e:
        return jsonify({'error_type': 'unknown', 'error': str(e)}), 500