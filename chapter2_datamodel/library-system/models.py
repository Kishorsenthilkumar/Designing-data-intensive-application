import sqlalchemy 
from sqlalchemy import VARCHAR, Boolean, Column, Integer, String, ForeignKey , TIMESTAMP
from database import Base



class Book(Base):
    __tablename__ = "books"
    book_id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    author = Column(String, index=True)
    available = Column(Boolean, default=True,index=True) 

class Member(Base):
    __tablename__="members"
    member_id=Column(Integer,primary_key=True,index=True)
    name=Column(VARCHAR(50))
    email=Column(VARCHAR(50),unique=True)

class Borrowing(Base):
    __tablename__="borrowings"
    borrow_id=Column(Integer,primary_key=True,index=True)
    member_id=Column(Integer,ForeignKey('members.member_id'))
    book_id = Column(Integer,ForeignKey('books.book_id'))
    borrowed_date=Column(TIMESTAMP)
    return_date=Column(TIMESTAMP,default=None)