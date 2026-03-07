from datetime import date
from enum import Enum
from pydantic import BaseModel


class BookGenre(str, Enum):  # Inheriting from str helps with JSON serialization
    FANTASY = "fantasy"
    SCI_FI = "sci-fi"
    DYSTOPIAN = "dystopian"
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

    @property
    def display_name(self):
        """Returns a formatted name for display purposes"""
        return self.value.replace("-", " ").title()


class Edition(BaseModel):
    edition: str  # e.g., "Hardcover", "Special Anniversary", "E-book"
    year: int
    publisher: str
    format: str
    release_date: date


class Book(BaseModel):
    id: int
    title: str
    author: str
    genre: str
    editions: list[Edition] = []  # default to an emmpty list if not set in model
