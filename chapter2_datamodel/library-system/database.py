import sqlalchemy
from sqlalchemy.orm import sessionmaker,declarative_base
engine=sqlalchemy.create_engine("postgresql://postgres:postgres@localhost:5432/librarydb")

Base=declarative_base()

SessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)


def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

