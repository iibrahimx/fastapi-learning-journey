from datetime import date
from enum import Enum
from pydantic import BaseModel, Field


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


class Edition(BaseModel):
    edition: str  # e.g., "Hardcover", "Special Anniversary", "E-book"
    year: int
    publisher: str
    format: str
    release_date: date


class BookBase(BaseModel):
    title: str
    author: str
    genre: BookGenre  # Limit the genres that could be passed into the api
    editions: list[Edition] = []  # default to an emmpty list if not set in model


class BookCreate(BookBase):
    pass


class BookWithID(BookBase):
    id: int
