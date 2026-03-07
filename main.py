from fastapi import FastAPI, HTTPException
from data.books import BOOKS

app = FastAPI()


# GET request
@app.get("/books")
async def get_all_books() -> list[dict]:
    return BOOKS


# GET request - get a single item
@app.get("/books/{book_id}")
async def get_a_book(book_id: int) -> dict:
    book = next((b for b in BOOKS if b["id"] == book_id), None)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


# GET books by genre
@app.get("/books/genre/{genre}")
async def books_for_genre(genre: str) -> list[dict]:
    return [b for b in BOOKS if b["genre"].lower() == genre.lower()]


# GET request
@app.get("/")
async def index() -> dict[str, str]:
    return {"message": "hello world!"}


@app.get("/about")
async def about() -> str:
    return "Learning a new framework."
