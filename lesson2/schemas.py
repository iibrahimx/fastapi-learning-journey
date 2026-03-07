from datetime import date
from enum import Enum
from pydantic import BaseModel


class BookURLChoices(Enum):
    FANTANSY = "fantasy"
    SCI_FI = "sci-fi"
    THRILLER = "thriller"
    SELF_HELP = "self-help"
    PRODUCTIVITY = "productivity"
    FICTION = "fiction"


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
