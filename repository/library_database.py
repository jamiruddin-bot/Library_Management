import mysql.connector

from config import DB_CONFIG
from model.book import Book


# Database work only. When a "with" block ends, the cursor and the connection
# are closed automatically, so nothing stays open when the program exits.
class LibraryDatabase:
    def connect(self):
        return mysql.connector.connect(**DB_CONFIG)

    # Runs once when the program starts
    def check_connection(self):
        try:
            with self.connect():
                print("Connected to MySQL successfully.")
                return True
        except mysql.connector.Error as error:
            print(f"Could not connect to MySQL: {error}")
            print("Check that MySQL Server is running, the user and password in")
            print("config.py are correct, and schema.sql has been run.")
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
        with self.connect() as connection:
            with connection.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM books ORDER BY book_id")
                return [Book(**row) for row in cursor.fetchall()]

    def get_book(self, book_id):
        with self.connect() as connection:
            with connection.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM books WHERE book_id = %s", (book_id,))
                row = cursor.fetchone()
                return Book(**row) if row else None

    def add_book(self, book):
        with self.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO books (title, author, status) VALUES (%s, %s, %s)",
                    (book.title, book.author, book.status),
                )
                connection.commit()
                book.book_id = cursor.lastrowid
                return book

    # Saves a new title, author or status
    def update_book(self, book):
        with self.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "UPDATE books SET title = %s, author = %s, status = %s WHERE book_id = %s",
                    (book.title, book.author, book.status, book.book_id),
                )
                connection.commit()

    def delete_book(self, book_id):
        with self.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute("DELETE FROM books WHERE book_id = %s", (book_id,))
                connection.commit()
