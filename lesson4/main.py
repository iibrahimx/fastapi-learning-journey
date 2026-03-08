from fastapi import FastAPI, HTTPException, Path, Query
from data.books import BOOKS
from lesson4.schemas import BookGenre, BookCreate, BookWithID
from typing import Annotated

app = FastAPI()


# GET books by genre using query parameter or default to every book if genre isn't provided
# i.e filter the return books if it exists
@app.get("/books")
async def get_books(
    genre: BookGenre | None = None,
    q: Annotated[str | None, Query(max_length=15)] = None,
) -> list[BookWithID]:
    book_list = [BookWithID(**b) for b in BOOKS]

    # Filter by genre first (if provided)
    if genre:
        book_list = [
            b for b in book_list if b.genre.value.lower() == genre.value.lower()
        ]

    if q:
        book_list = [b for b in book_list if q.lower() in b.title.lower()]

    return book_list


# List all available genres
@app.get("/genres")
async def list_genres():
    return {
        "genres": [genre.value for genre in BookGenre],
        "display_names": [genre.display_name for genre in BookGenre],
    }


# GET request - get a single item
@app.get("/books/{book_id}")
async def get_a_book(book_id: Annotated[int, Path(title="The band ID")]) -> BookWithID:
    book = next((BookWithID(**b) for b in BOOKS if b["id"] == book_id), None)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


# GET books by genre
@app.get("/books/genre/{genre}")
async def books_for_genre(genre: BookGenre) -> list[dict]:
    return [b for b in BOOKS if b["genre"].lower() == genre.value]


# POST request
@app.post("/books")
async def create_book(book_data: BookCreate) -> BookWithID:
    new_id = BOOKS[-1]["id"] + 1 if BOOKS else 1
    book = BookWithID(id=new_id, **book_data.model_dump())
    BOOKS.append(book.model_dump())
    return book
