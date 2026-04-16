from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from .history import History

def init_db(app):
    db.init_app(app)
    with app.app_context():
        db.create_all()

__all__ = ['db', 'History', 'init_db']