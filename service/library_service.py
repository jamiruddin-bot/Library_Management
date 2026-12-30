from fastapi import HTTPException, status

from model.book import Book
from repository.library_database import LibraryDatabase
from schema import BookInput


# Library rules (does the book exist, is it already borrowed, and so on)
class LibraryService:
    def __init__(self):
        self.database = LibraryDatabase()

    def display_books(self):
        return self.database.get_all_books()

    def find_book(self, book_id: int):
        book = self.database.get_book(book_id)
        if book is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No book found with ID {book_id}",
            )
        return book

    def add_book(self, book_input: BookInput):
        self.check_empty_input(book_input)
        book = self.database.add_book(Book(book_input.title, book_input.author))
        return {"message": f"Book added: {book.display()}"}

    def edit_book(self, book_id: int, book_input: BookInput):
        book = self.find_book(book_id)
        self.check_empty_input(book_input)
        book.title = book_input.title
        book.author = book_input.author
        self.database.update_book(book)
        return {"message": f"Book updated: {book.display()}"}

    def delete_book(self, book_id: int):
        book = self.find_book(book_id)
        self.database.delete_book(book_id)
        return {"message": f"Book deleted: {book.title}"}

    def borrow_book(self, book_id: int):
        book = self.find_book(book_id)
        if not book.is_available():
            raise self.bad_request(f"'{book.title}' is already borrowed")
        book.status = "Borrowed"
        self.database.update_book(book)
        return {"message": f"Book borrowed: {book.display()}"}

    def return_book(self, book_id: int):
        book = self.find_book(book_id)
        if book.is_available():
            raise self.bad_request(f"'{book.title}' is already available")
        book.status = "Available"
        self.database.update_book(book)
        return {"message": f"Book returned: {book.display()}"}

    # ---------- Helper methods ----------
    def check_empty_input(self, book_input: BookInput):
        if not book_input.title or not book_input.author:
            raise self.bad_request("Title and author cannot be empty")

    def bad_request(self, message: str):
        return HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=message)
