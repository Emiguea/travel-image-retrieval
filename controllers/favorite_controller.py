from flask import request, jsonify
from services.favorite_service import FavoriteService
from exceptions import DatabaseError, BusinessError

favorite_service = FavoriteService()

def get_favorites():
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        favorites = favorite_service.get_favorites(page, per_page)
        return jsonify(favorites)
    except DatabaseError as e:
        return jsonify({'error_type': 'database', 'error': e.message}), 500
    except Exception as e:
        return jsonify({'error_type': 'unknown', 'error': str(e)}), 500

def get_favorite_detail(favorite_id):
    try:
        favorite = favorite_service.get_favorite_by_id(favorite_id)
        if not favorite:
            return jsonify({'error_type': 'business', 'error': 'Favorite not found'}), 404
        return jsonify(favorite)
    except DatabaseError as e:
        return jsonify({'error_type': 'database', 'error': e.message}), 500
    except Exception as e:
        return jsonify({'error_type': 'unknown', 'error': str(e)}), 500

def add_favorite():
    try:
        data = request.get_json()
        if favorite_service.check_favorite_exists(data.get('image_path')):
            return jsonify({'error_type': 'business', 'error': 'Image already in favorites'}), 400
        favorite_id = favorite_service.add_favorite(data)
        return jsonify({'favorite_id': favorite_id}), 201
    except BusinessError as e:
        return jsonify({'error_type': 'business', 'error': e.message}), 400
    except DatabaseError as e:
        return jsonify({'error_type': 'database', 'error': e.message}), 500
    except Exception as e:
        return jsonify({'error_type': 'unknown', 'error': str(e)}), 500

def delete_favorite(favorite_id):
    try:
        success = favorite_service.delete_favorite(favorite_id)
        if not success:
            return jsonify({'error_type': 'business', 'error': 'Favorite not found'}), 404
        return jsonify({'message': 'Favorite deleted successfully'}), 200
    except BusinessError as e:
        return jsonify({'error_type': 'business', 'error': e.message}), 400
    except DatabaseError as e:
        return jsonify({'error_type': 'database', 'error': e.message}), 500
    except Exception as e:
        return jsonify({'error_type': 'unknown', 'error': str(e)}), 500