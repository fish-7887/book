from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Book(db.Model):
    __tablename__ = 'books'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    status = db.Column(db.Enum('unread', 'reading', 'completed'), default='unread')
    rating = db.Column(db.Integer, default=0)
    notes = db.Column(db.Text, nullable=True)
    
    def to_dict(self):
        status_map = {
            'unread': '未读',
            'reading': '阅读中',
            'completed': '已读完'
        }
        return {
            'id': self.id,
            'title': self.title,
            'author': self.author,
            'status': self.status,
            'status_text': status_map.get(self.status, self.status),
            'rating': self.rating,
            'notes': self.notes
        }