from fastapi import APIRouter, Depends, HTTPException, status
from app.database import get_db, Base, engine
from sqlalchemy.orm import Session
from app.services.product import (
    get_all_products_service,
    create_product_service,
    get_product_by_id_service,
    update_product_service,
    delete_product_service
)
from app.schemas.product import CreateProduct

Base.metadata.create_all(engine)

router = APIRouter(prefix='/products', tags=['Products'])

@router.get('/')
def get_all_products(db: Session = Depends(get_db)):
    data = get_all_products_service(db)
    return {
        'message': 'Success!',
        'data': data
    }
    
@router.post('/')
def create_product(new_product: CreateProduct, db: Session = Depends(get_db)):
    data = create_product_service(new_product, db)
    return {
        'message': 'Success!',
        'data': data
    }   

@router.get('/{id}')
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    data = get_product_by_id_service(id, db)
    if data is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, 'Product Not Found')
    return {
        'message': 'Success!',
        'data': data
    }    
    
@router.put('/{id}')
def update_product(id: int, update_product: CreateProduct, db: Session = Depends(get_db)):
    data = update_product_service(id, update_product , db)
    if data is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, 'Product Not Found')
    return {
        'message': 'Success!',
        'data': data
    }  
    
@router.delete('/{id}')
def delete_product(id: int, db: Session = Depends(get_db)):
    data = delete_product_service(id, db)
    if data is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, 'Product Not Found')
    return {
        'message': 'Success!',
        'data': data
    }  