from fastapi import FastAPI, HTTPException
from data.books import BOOKS

app = FastAPI()

# List of hard-coded books


# GET request
@app.get("/books")
async def get_all_books() -> list[dict]:
    return BOOKS


# GET request - get a single item
@app.get("/books/{band_id}")
async def get_a_book(band_id: int) -> dict:
    book = next((b for b in BOOKS if b["id"] == band_id), None)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


# GET request
@app.get("/")
async def index() -> dict[str, str]:
    return {"message": "hello world!"}


@app.get("/about")
async def about() -> str:
    return "Learning a new framework."
