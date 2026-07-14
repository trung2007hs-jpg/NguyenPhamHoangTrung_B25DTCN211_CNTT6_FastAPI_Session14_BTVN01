from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine

URL = 'mysql+pymysql://root:trung2007@localhost:3306/demo_db'

engine = create_engine(URL)
Base = declarative_base()

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()



