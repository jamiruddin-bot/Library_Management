from pydantic import BaseModel, ConfigDict, Field


# Data that comes from the frontend when a book is added or edited
class BookInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)  # "  " becomes ""

    title: str = Field(max_length=200)
    author: str = Field(max_length=100)


# Data that goes back to the frontend
class BookResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    book_id: int
    title: str
    author: str
    status: str
