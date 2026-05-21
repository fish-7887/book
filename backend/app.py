from flask import Flask, request, jsonify
from flask_cors import CORS
from config import Config
from models import db, Book

app = Flask(__name__)
app.config.from_object(Config)
CORS(app)
db.init_app(app)

# 创建表
with app.app_context():
    db.create_all()
    print("✅ 数据库连接成功，表已创建")

# ========== API 路由 ==========

# 获取所有图书
@app.route('/api/books', methods=['GET'])
def get_books():
    books = Book.query.order_by(Book.id.desc()).all()
    return jsonify([b.to_dict() for b in books])

# 搜索图书
@app.route('/api/books/search', methods=['GET'])
def search_books():
    keyword = request.args.get('q', '')
    books = Book.query.filter(
        Book.title.contains(keyword) | Book.author.contains(keyword)
    ).all()
    return jsonify([b.to_dict() for b in books])

# 获取单本图书
@app.route('/api/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    book = Book.query.get(book_id)
    if not book:
        return jsonify({'error': '图书不存在'}), 404
    return jsonify(book.to_dict())

# 添加图书
@app.route('/api/books', methods=['POST'])
def add_book():
    data = request.get_json()
    
    if not data.get('title') or not data.get('author'):
        return jsonify({'error': '书名和作者不能为空'}), 400
    
    new_book = Book(
        title=data['title'],
        author=data['author'],
        status=data.get('status', 'unread'),
        rating=data.get('rating', 0),
        notes=data.get('notes', '')
    )
    db.session.add(new_book)
    db.session.commit()
    return jsonify(new_book.to_dict()), 201

# 更新图书
@app.route('/api/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    book = Book.query.get(book_id)
    if not book:
        return jsonify({'error': '图书不存在'}), 404
    
    data = request.get_json()
    if 'title' in data:
        book.title = data['title']
    if 'author' in data:
        book.author = data['author']
    if 'status' in data:
        book.status = data['status']
    if 'rating' in data:
        book.rating = data['rating']
    if 'notes' in data:
        book.notes = data['notes']
    
    db.session.commit()
    return jsonify(book.to_dict())

# 删除图书
@app.route('/api/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    book = Book.query.get(book_id)
    if not book:
        return jsonify({'error': '图书不存在'}), 404
    
    db.session.delete(book)
    db.session.commit()
    return jsonify({'message': '删除成功'})

# 统计数据
@app.route('/api/books/stats/count', methods=['GET'])
def get_stats():
    total = Book.query.count()
    unread = Book.query.filter_by(status='unread').count()
    reading = Book.query.filter_by(status='reading').count()
    completed = Book.query.filter_by(status='completed').count()
    
    return jsonify({
        'total': total,
        'unread': unread,
        'reading': reading,
        'completed': completed
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)























































    