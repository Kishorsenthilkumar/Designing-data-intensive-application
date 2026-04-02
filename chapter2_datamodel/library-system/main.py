from datetime import datetime
from fastapi import FastAPI,Depends,HTTPException
from pydantic import BaseModel
from database import get_db
from sqlalchemy.orm import Session
import models
from database import engine

models.Base.metadata.create_all(bind=engine)

app=FastAPI()



class CreateBook(BaseModel):
    
    title:str
    author:str
    available:bool

class CreateMember(BaseModel):
     
     name:str
     email:str

class CreateBorrower(BaseModel):

    book_id:int
    member_id:int

@app.post("/books")
def add_new_book(books:CreateBook,db:Session=Depends(get_db)):
    
    db_book=models.Book(
        title=books.title,
        author=books.author,
        available=True
    )
    db.add(db_book)
    db.commit()
    db.refresh(db_book)

    return db_book

@app.post("/members")
def member_register(member:CreateMember,db:Session=Depends(get_db)):

    db_member=models.Member(
        name=member.name,
        email=member.email
    )
    
    db.add(db_member)
    db.commit()
    db.refresh(db_member)

    return db_member


@app.post(f"/borrow")
def borrower(borrow:CreateBorrower,db:Session=Depends(get_db)):

    book=db.query(models.Book).filter(models.Book.book_id==borrow.book_id).first()

    if not book:
        raise   HTTPException(status_code=404,detail="book not found")

    if not book.available:
        raise HTTPException(status_code=400,detail="book already borrowed")

    db_borrow=models.Borrowing(
        book_id=borrow.book_id,
        member_id=borrow.member_id,
        borrowed_date=datetime.now(),
        return_date=None)

    book.available=False
    db.add(db_borrow)
    db.commit()
    db.refresh(db_borrow)


    return db_borrow

@app.get("/books/available")
def books_available(db:Session=Depends(get_db)):
    stock=db.query(models.Book).filter(models.Book.available==True).all()
    return stock


@app.put("/return/{borrow_id}")
def return_book(borrow_id:int,db:Session=Depends(get_db)):

    borrowing=db.query(models.Borrowing).filter(models.Borrowing.borrow_id==borrow_id).first()
    if not borrowing:
        raise HTTPException(status_code=404,detail="no one borrowed with this id")

    book=db.query(models.Book).filter(models.Book.book_id==borrowing.book_id).first()
    book.available=True
    borrowing.return_date=datetime.now()

    db.commit()
    db.refresh(borrowing)

    return borrowing

@app.get("/members/{member_id}/books")
def member_borrowed(member_id:int,db:Session=Depends(get_db)):

    book_borrow=db.query(models.Borrowing.book_id).filter(models.Borrowing.member_id==member_id , models.Borrowing.return_date==None).all()
    return book_borrow

