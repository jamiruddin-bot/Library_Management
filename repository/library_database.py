from sqlalchemy.exc import SQLAlchemyError

from database import SessionLocal, engine
from model.book import Book


# Database work only. When a "with" block ends, the session
# is closed automatically, so nothing stays open when the program exits.
class LibraryDatabase:
    # Runs once when the program starts
    def check_connection(self):
        try:
            with engine.connect():
                print("Connected to the database successfully.")
                return True
        except SQLAlchemyError as error:
            print(f"Could not connect to the database: {error}")
            print("Own computer: check that MySQL is running and config.py is correct.")
            print("Render: check the DATABASE_URL environment variable.")
            return False

    # Adds sample books only when the table is empty, so saved data is kept
    def add_sample_books(self):
        if self.get_all_books():
            return
        self.add_book(Book("Pather Panchali", "Bibhutibhushan Bandyopadhyay"))
        self.add_book(Book("Gitanjali", "Rabindranath Tagore"))
        self.add_book(Book("Agnibina", "Kazi Nazrul Islam"))
        self.add_book(Book("Nondito Noroke", "Humayun Ahmed"))
        self.add_book(Book("Lalsalu", "Syed Waliullah"))
        print("Five sample books added.")

    def get_all_books(self):
        with SessionLocal() as connection:
            return connection.query(Book).order_by(Book.book_id).all()

    def get_book(self, book_id):
        with SessionLocal() as connection:
            return connection.query(Book).filter(Book.book_id == book_id).first()

    def add_book(self, book):
        with SessionLocal() as connection:
            connection.add(book)
            connection.commit()
            connection.refresh(book)
            return book

    # Saves a new title, author or status
    def update_book(self, book):
        with SessionLocal() as connection:
            connection.merge(book)
            connection.commit()

    def delete_book(self, book_id):
        with SessionLocal() as connection:
            connection.query(Book).filter(Book.book_id == book_id).delete()
            connection.commit()
