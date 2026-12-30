from fastapi import APIRouter, status

from schema import BookInput, BookResponse
from service.library_service import LibraryService

router = APIRouter(prefix="/books", tags=["books"])


@router.get("", response_model=list[BookResponse])
def display_books():
    service = LibraryService()
    return service.display_books()


@router.get("/{book_id}", response_model=BookResponse)
def find_book(book_id: int):
    service = LibraryService()
    return service.find_book(book_id)


@router.post("", status_code=status.HTTP_201_CREATED)
def add_book(book: BookInput):
    service = LibraryService()
    return service.add_book(book)


@router.patch("/{book_id}")
def edit_book(book_id: int, book: BookInput):
    service = LibraryService()
    return service.edit_book(book_id, book)


@router.delete("/{book_id}")
def delete_book(book_id: int):
    service = LibraryService()
    return service.delete_book(book_id)


@router.patch("/{book_id}/borrow")
def borrow_book(book_id: int):
    service = LibraryService()
    return service.borrow_book(book_id)


@router.patch("/{book_id}/return")
def return_book(book_id: int):
    service = LibraryService()
    return service.return_book(book_id)
