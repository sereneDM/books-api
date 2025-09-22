from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Books API")

# Fake in-memory DB
books_db = []

# Pydantic model for validation
class Book(BaseModel):
    id: int
    title: str
    author: str
    year: int

# Root endpoint
@app.get("/")
def root():
    return {"message": "Welcome to the Books API!"}

# Get all books
@app.get("/books", response_model=List[Book])
def get_books():
    return books_db

# Get a book by ID
@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int):
    for book in books_db:
        if book.id == book_id:
            return book
    return {"error": "Book not found"}

# Add a new book
@app.post("/books", response_model=Book)
def add_book(book: Book):
    books_db.append(book)
    return book

# Delete a book
@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    global books_db
    books_db = [book for book in books_db if book.id != book_id]
    return {"message": f"Book {book_id} deleted"}
