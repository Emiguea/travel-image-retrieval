from datetime import datetime
from models import db, Favorite
from exceptions import DatabaseError, BusinessError

class FavoriteService:
    def __init__(self):
        pass

    def add_favorite(self, data):
        try:
            if not data.get('image_path'):
                raise BusinessError("图像路径不能为空")
            favorite = Favorite(
                image_path=data.get('image_path'),
                image_name=data.get('image_name'),
                description=data.get('description'),
                created_at=datetime.utcnow()
            )
            db.session.add(favorite)
            db.session.commit()
            return favorite.id
        except BusinessError:
            raise
        except Exception as e:
            db.session.rollback()
            raise DatabaseError(f"添加收藏失败: {str(e)}")

    def get_favorites(self, page=1, per_page=20):
        try:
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
        except Exception as e:
            raise DatabaseError(f"获取收藏列表失败: {str(e)}")

    def get_favorite_by_id(self, favorite_id):
        try:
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
        except Exception as e:
            raise DatabaseError(f"获取收藏详情失败: {str(e)}")

    def delete_favorite(self, favorite_id):
        try:
            favorite = Favorite.query.get(favorite_id)
            if not favorite:
                raise BusinessError("收藏不存在")
            db.session.delete(favorite)
            db.session.commit()
            return True
        except BusinessError:
            raise
        except Exception as e:
            db.session.rollback()
            raise DatabaseError(f"删除收藏失败: {str(e)}")

    def check_favorite_exists(self, image_path):
        try:
            favorite = Favorite.query.filter_by(image_path=image_path).first()
            return favorite is not None
        except Exception as e:
            raise DatabaseError(f"检查收藏是否存在失败: {str(e)}")