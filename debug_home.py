from app import create_app
from app.models import Book, Announcement

app = create_app()
with app.app_context():
    # Test the home route query
    featured_books = Book.query.filter_by(featured=True).limit(4).all()
    announcements = Announcement.query.order_by(Announcement.date_posted.desc()).limit(3).all()
    
    print(f"Featured books count: {len(featured_books)}")
    for i, book in enumerate(featured_books):
        print(f"  {i+1}. {book.title} - cover_image: {book.cover_image}")
    
    print(f"Announcements count: {len(announcements)}")
    for i, ann in enumerate(announcements):
        print(f"  {i+1}. {ann.title} - {ann.date_posted}")
