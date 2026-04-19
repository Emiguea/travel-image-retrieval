from datetime import datetime
from models import db, History

class HistoryService:
    def __init__(self):
        pass

    def add_history(self, data):
        try:
            history = History(
                query_type=data.get('query_type'),
                query_data=data.get('query_data'),
                results_count=data.get('results_count'),
                created_at=datetime.utcnow()
            )
            db.session.add(history)
            db.session.commit()
            return history.id
        except Exception as e:
            db.session.rollback()
            raise e

    def get_history(self, page=1, per_page=10):
        paginated_history = History.query.order_by(History.created_at.desc()).paginate(
            page=page, per_page=per_page, error_out=False
        )
        return {
            'items': [
                {
                    'id': h.id,
                    'query_type': h.query_type,
                    'query_data': h.query_data,
                    'results_count': h.results_count,
                    'created_at': h.created_at.isoformat()
                }
                for h in paginated_history.items
            ],
            'total': paginated_history.total,
            'pages': paginated_history.pages,
            'current_page': paginated_history.page
        }

    def get_history_by_id(self, history_id):
        history = History.query.get(history_id)
        if not history:
            return None
        return {
            'id': history.id,
            'query_type': history.query_type,
            'query_data': history.query_data,
            'results_count': history.results_count,
            'created_at': history.created_at.isoformat()
        }

    def delete_history(self, history_id):
        try:
            history = History.query.get(history_id)
            if not history:
                return False
            db.session.delete(history)
            db.session.commit()
            return True
        except Exception as e:
            db.session.rollback()
            raise e