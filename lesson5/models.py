from datetime import date
from enum import Enum
from pydantic import BaseModel
from sqlmodel import SQLModel, Field, Relationship


class BookGenre(str, Enum):  # Inheriting from str helps with JSON serialization
    FANTASY = "fantasy"
    SCI_FI = "sci-fi"
    DYSTOPIAN = "dystopian"
    DARK_FANTASY = "dark fantasy"
    THRILLER = "thriller"
    SELF_HELP = "self-help"
    PRODUCTIVITY = "productivity"
    FICTION = "fiction"
    HORROR = "horror"
    CLASSIC = "classic"
    HISTORICAL_FICTION = "historical-fiction"
    NON_FICTION = "non-fiction"
    MEMOIR = "memoir"
    YOUNG_ADULT = "young-adult"

    @classmethod
    def _missing_(cls, value):
        if isinstance(value, str):
            value = value.lower().replace(" ", "-")
            for member in cls:
                if member.value == value:
                    return member

    @property
    def display_name(self):
        """Returns a formatted name for display purposes"""
        return self.value.replace("-", " ").title()


# -----------------
# Edition models
# -----------------
class EditionBase(SQLModel):
    edition: str  # e.g., "Hardcover", "Special Anniversary", "E-book"
    year: int
    publisher: str
    format: str
    release_date: date
    pages: int | None = None


class EditionCreate(EditionBase):
    pass


class EditionRead(EditionBase):
    id: int


class Edition(EditionBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    book_id: int = Field(
        foreign_key="book.id"
    )  # every edition belongs to a book i.e book_id in edition points to a row in book.
    book: "Book" = Relationship(back_populates="editions")


# -----------------
# Book models
# -----------------
class BookBase(SQLModel):
    title: str
    author: str
    genre: BookGenre  # Limit the genres that could be passed into the api


class BookCreate(BookBase):
    editions: list[EditionCreate] | None = None


class BookRead(BookBase):
    id: int
    editions: list[EditionRead] = []


class Book(BookBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    editions: list[Edition] = Relationship(back_populates="book")
