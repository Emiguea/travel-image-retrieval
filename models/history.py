from . import db

class History(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    query_type = db.Column(db.String(50), nullable=False)
    query_data = db.Column(db.String(255), nullable=False)
    results_count = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False)
    
    def __repr__(self):
        return f'<History {self.id}>'