from app import create_app
from app.models import Book, Announcement

app = create_app()
with app.app_context():
    print(f'Books: {Book.query.count()}')
    print(f'Announcements: {Announcement.query.count()}')
    print(f'Featured books: {Book.query.filter_by(featured=True).count()}')
    
    # Show first few books
    books = Book.query.limit(5).all()
    print('Sample books:')
    for book in books:
        print(f'  - {book.title} by {book.author} (featured: {book.featured})')
    
    # Show announcements
    announcements = Announcement.query.limit(3).all()
    print('Sample announcements:')
    for ann in announcements:
        print(f'  - {ann.title}: {ann.content[:50]}...')
