from sqlalchemy import Column, Integer, String, Float
from app.database import Base

class ProductsModel(Base):
    __tablename__ = 'products'
    id = Column(Integer, autoincrement=True, primary_key=True)
    name = Column(String)
    price = Column(Float)
    