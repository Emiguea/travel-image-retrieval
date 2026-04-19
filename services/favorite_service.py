from datetime import datetime
from models import db, Favorite

class FavoriteService:
    def __init__(self):
        pass

    def add_favorite(self, data):
        try:
            favorite = Favorite(
                image_path=data.get('image_path'),
                image_name=data.get('image_name'),
                description=data.get('description'),
                created_at=datetime.utcnow()
            )
            db.session.add(favorite)
            db.session.commit()
            return favorite.id
        except Exception as e:
            db.session.rollback()
            raise e

    def get_favorites(self, page=1, per_page=20):
        paginated_favorites = Favorite.query.order_by(Favorite.created_at.desc()).paginate(
            page=page, per_page=per_page, error_out=False
        )
        return {
            'items': [
                {
                    'id': f.id,
                    'image_path': f.image_path,
                    'image_name': f.image_name,
                    'description': f.description,
                    'created_at': f.created_at.isoformat()
                }
                for f in paginated_favorites.items
            ],
            'total': paginated_favorites.total,
            'pages': paginated_favorites.pages,
            'current_page': paginated_favorites.page
        }

    def get_favorite_by_id(self, favorite_id):
        favorite = Favorite.query.get(favorite_id)
        if not favorite:
            return None
        return {
            'id': favorite.id,
            'image_path': favorite.image_path,
            'image_name': favorite.image_name,
            'description': favorite.description,
            'created_at': favorite.created_at.isoformat()
        }

    def delete_favorite(self, favorite_id):
        try:
            favorite = Favorite.query.get(favorite_id)
            if not favorite:
                return False
            db.session.delete(favorite)
            db.session.commit()
            return True
        except Exception as e:
            db.session.rollback()
            raise e

    def check_favorite_exists(self, image_path):
        favorite = Favorite.query.filter_by(image_path=image_path).first()
        return favorite is not None