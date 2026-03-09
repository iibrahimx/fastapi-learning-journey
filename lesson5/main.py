from fastapi import FastAPI, HTTPException, Path, Query, Depends

# from contextlib import asynccontextmanager

from sqlalchemy.orm import selectinload
from sqlmodel import Session, select
from lesson5.db import init_db, get_session
from lesson5.models import BookGenre, BookCreate, Book, BookRead, Edition
from typing import Annotated


# REMOVE LIFESPAN EVENT so alembic will be the only one managing the database and not fastapi
# # Create a lifespan event
# # Run code when the app starts
# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     # Create database tables when the app starts
#     init_db()
#     yield


# # Create the FastAPI and attach the startup lifespan function
# app = FastAPI(lifespan=lifespan)

# Create the FastAPI without the startup lifespan function
app = FastAPI()


# GET all books
# Optionally filter by genre and/or search by title using query parameters
@app.get("/books", response_model=list[BookRead])
async def get_books(
    genre: BookGenre | None = None,
    q: Annotated[str | None, Query(max_length=50)] = None,
    session: Session = Depends(get_session),
) -> list[Book]:
    # Build a query and tell SQLAlchemy to also load editions
    statement = select(Book).options(selectinload(Book.editions))

    # If genre was provided, add genre filtering to the query
    if genre:
        statement = statement.where(Book.genre == genre)

    # Run the query and get all matching books
    book_list = session.exec(statement).all()

    # If q was provided, further filter books whose title contains q
    if q:
        book_list = [book for book in book_list if q.lower() in book.title.lower()]

    # Return the final list of books
    return book_list


# GET all available genres
@app.get("/genres")
async def list_genres():
    # Return both the raw enum values and their nicely formatted display names
    return {
        "genres": [genre.value for genre in BookGenre],
        "display_names": [genre.display_name for genre in BookGenre],
    }


# GET one book by its id
@app.get("/books/{book_id}", response_model=list[BookRead])
async def get_a_book(
    book_id: Annotated[int, Path(title="The book ID")],
    session: Session = Depends(get_session),
) -> Book:

    # # Look for the book in the database using its primary key
    # book = session.get(Book, book_id)

    # Get one book and also load its editions
    statement = (
        select(Book).options(selectinload(Book.editions)).where(Book.id == book_id)
    )
    book = session.exec(statement).first()

    # If no book was found, return a 404 error
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")

    # Return the found book
    return book


# POST a new book
@app.post("/books")
async def create_book(
    book_data: BookCreate, session: Session = Depends(get_session)
) -> Book:
    # Make a new Book object from the request body
    book = Book(
        title=book_data.title,
        author=book_data.author,
        genre=book_data.genre,
    )

    # Stage the book for saving in the database
    session.add(book)

    # Save it so it gets an id from the database
    session.commit()

    # Reload it so we can access the generated id
    session.refresh(book)

    # If the user sent editions, create them too
    if book_data.editions:
        for edition in book_data.editions:
            # Make one Edition object and link it to the book with book_id
            edition_obj = Edition(
                edition=edition.edition,
                year=edition.year,
                publisher=edition.publisher,
                format=edition.format,
                release_date=edition.release_date,
                book_id=book.id,
            )

            # Stage this edition for saving
            session.add(edition_obj)

        # Save all the editions
        session.commit()

        # Refresh the book again after saving related editions
        session.refresh(book)

    # Send the saved book back in the response
    return book
