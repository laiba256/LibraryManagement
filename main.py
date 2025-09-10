
from fastapi import Body, FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
import models
from database import engine, SessionLocal, Base
from schemas import BookCreate
import schemas

# Create tables in the database
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library Management API")

# Dependency - Get DB session for each request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

app = FastAPI()

@app.post("/books/")
def create_book(
    book: schemas.BookCreate = Body(None),
    title: str = Query(None),
    author: str = Query(None),
    year: int = Query(None),
    db: Session = Depends(get_db)
):
    # if JSON body was provided, use it
    if book and book.title and book.author and book.year:
        new_book = models.Book(**book.dict())
    else:
        # otherwise use query params
        if not (title and author and year):
            return {"error": "You must provide either JSON body or query parameters"}
        new_book = models.Book(title=title, author=author, year=year)

    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book
# ✅ Read all books
@app.get("/books/")
def get_books(db: Session = Depends(get_db)):
    return db.query(models.Book).all()

# ✅ Read book by ID
@app.get("/books/{book_id}")
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

# ✅ Update book
@app.put("/books/{book_id}")
def update_book(book_id: int, title: str, author: str, year: int, db: Session = Depends(get_db)):
    book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    book.title = title
    book.author = author
    book.year = year
    db.commit()
    return book

# ✅ Delete book
@app.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    db.delete(book)
    db.commit()
    return {"message": "Book deleted successfully"}
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World"}
