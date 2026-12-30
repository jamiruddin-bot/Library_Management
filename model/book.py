# Holds the data of one book and knows how to display it
from sqlalchemy import Column, Integer, String

from database import Base


class Book(Base):
    __tablename__ = "books"
    book_id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    author = Column(String(100), nullable=False)
    status = Column(String(20), nullable=False, default="Available")

    def __init__(self, title, author, status="Available", book_id=None):
        self.book_id = book_id  # The database generates this automatically
        self.title = title
        self.author = author
        self.status = status

    def is_available(self):
        return self.status == "Available"

    # Text used in the messages shown to the user
    def display(self):
        return f"[{self.book_id}] {self.title} by {self.author} - {self.status}"
