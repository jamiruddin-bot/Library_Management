# Holds the data of one book and knows how to display it
class Book:
    def __init__(self, title, author, status="Available", book_id=None):
        self.book_id = book_id  # MySQL generates this automatically
        self.title = title
        self.author = author
        self.status = status

    def is_available(self):
        return self.status == "Available"

    # Text used in the messages shown to the user
    def display(self):
        return f"[{self.book_id}] {self.title} by {self.author} - {self.status}"
