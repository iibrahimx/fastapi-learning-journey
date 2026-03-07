from fastapi import FastAPI, HTTPException
from data.books import BOOKS
from lesson2.schemas import BookGenre, Book

app = FastAPI()


# # GET all books
# @app.get("/books")
# async def get_all_books() -> list[Book]:
#     return [Book(**b) for b in BOOKS]


# GET books by genre using query parameter or default to every book if genre isn't provided
# i.e filter the return books if it exists
@app.get("/books")
async def get_books_by_genre(
    genre: BookGenre | None = None, has_editions: bool = False
) -> list[Book]:
    book_list = [Book(**b) for b in BOOKS]

    # Filter by genre first (if provided)
    if genre:
        book_list = [b for b in book_list if b.genre.lower() == genre.value.lower()]

    # Then filter by editions status
    if has_editions is True:
        # Return ONLY books WITH editions
        book_list = [b for b in book_list if len(b.editions) > 0]

    elif has_editions is False:
        # Return ONLY books WITHOUT editions
        book_list = [b for b in book_list if len(b.editions) == 0]
    # If has_editions is None, return all books (no filtering)

    return book_list


"""
#========================
# ALTERNATIVELY
#========================

@app.get("/books")
async def get_books_by_genre(
    genre: BookGenre | None = None, 
    has_editions: bool | None = None  # Changed to Optional
) -> list[Book]:
    book_list = [Book(**b) for b in BOOKS]

    # Filter by genre
    if genre:
        book_list = [b for b in book_list if b.genre.lower() == genre.value.lower()]

    # Filter by editions status (only if specified)
    if has_editions is not None:
        if has_editions:
            book_list = [b for b in book_list if b.editions]  # With editions
        else:
            book_list = [b for b in book_list if not b.editions]  # Without editions

    return book_list

#========================
# OR
#========================
from enum import Enum

class EditionFilter(str, Enum):
    WITH_EDITIONS = "with"
    WITHOUT_EDITIONS = "without"
    ALL = "all"

@app.get("/books")
async def get_books_by_genre(
    genre: BookGenre | None = None,
    editions: EditionFilter = EditionFilter.ALL
) -> list[Book]:
    book_list = [Book(**b) for b in BOOKS]

    # Filter by genre
    if genre:
        book_list = [b for b in book_list if b.genre.lower() == genre.value.lower()]

    # Filter by editions
    if editions == EditionFilter.WITH_EDITIONS:
        book_list = [b for b in book_list if b.editions]
    elif editions == EditionFilter.WITHOUT_EDITIONS:
        book_list = [b for b in book_list if not b.editions]
    # ALL returns everything

    return book_list
"""


# List all available genres
@app.get("/genres")
async def list_genres():
    return {
        "genres": [genre.value for genre in BookGenre],
        "display_names": [genre.display_name for genre in BookGenre],
    }


# GET request - get a single item
@app.get("/books/{book_id}")
async def get_a_book(book_id: int) -> Book:
    book = next((Book(**b) for b in BOOKS if b["id"] == book_id), None)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


# GET books by genre
@app.get("/books/genre/{genre}")
async def books_for_genre(genre: BookGenre) -> list[dict]:
    return [b for b in BOOKS if b["genre"].lower() == genre.value]


# NOTE:
# # GET books by genre using query parameter or default to every book if genre isn't provided
# # i.e filter the return books if it exists
# @app.get("/books")
# async def get_books_by_genre(genre: BookGenre | None = None) -> list[Book]:
#     if genre:
#         return [Book(**b) for b in BOOKS if b["genre"].lower() == genre.value]
#     return [Book(**b) for b in BOOKS]
