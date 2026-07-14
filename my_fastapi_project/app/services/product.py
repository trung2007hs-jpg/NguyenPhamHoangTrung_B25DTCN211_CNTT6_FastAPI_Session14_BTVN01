from sqlalchemy.orm import Session
from app.models.product import ProductsModel
from app.schemas.product import CreateProduct

def get_all_products_service(db: Session):
    list_products = db.query(ProductsModel).all()
    return list_products

def create_product_service(new_product: CreateProduct, db: Session):
    product = ProductsModel(**new_product.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

def get_product_by_id_service(id: int, db: Session):
    product = db.query(ProductsModel).filter(ProductsModel.id == id).first()
    if product is None:
        return
    return product

def update_product_service(id: int, update_product: CreateProduct, db: Session):
    product = db.query(ProductsModel).filter(ProductsModel.id == id).first()
    if product is None:
        return
    for key, value in update_product.model_dump().items():
        setattr(product, key, value)
    db.commit()
    db.refresh(product)
    return product

def delete_product_service(id: int, db: Session):
    product = db.query(ProductsModel).filter(ProductsModel.id == id).first()
    if product is None:
        return
    db.delete(product)
    db.commit()
    return product