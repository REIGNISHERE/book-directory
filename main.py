from fastapi import FastAPI, HTTPException

app = FastAPI(title="Books API")

# Sample book data (acts like a simple in-memory database)
BOOKS = {
    "the hobbit": {
        "title": "The Hobbit",
        "author": "J.R.R. Tolkien",
        "year": 1937,
    },
    "1984": {
        "title": "1984",
        "author": "George Orwell",
        "year": 1949,
    },
    "things fall apart": {
        "title": "Things Fall Apart",
        "author": "Chinua Achebe",
        "year": 1958,
    },
}


@app.get("/")
def read_root():
    return {"message": "Welcome to the Books API!"}


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/books")
def get_books():
    return {"books": list(BOOKS.values())}


@app.get("/books/{book_title}")
def get_book(book_title: str):
    key = book_title.strip().lower()
    if key not in BOOKS:
        raise HTTPException(
            status_code=404,
            detail=f"Book '{book_title}' not found.",
        )
    return BOOKS[key]