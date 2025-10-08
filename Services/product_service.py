from sqlalchemy.orm import Session
from models import Product

def add_product(db: Session, product_data: dict):
    product = Product(**product_data)
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

def update_product(db: Session, product_id: int, update_data: dict):
    product = db.query(Product).get(product_id)
    if not product:
        return None
    for key, value in update_data.items():
        setattr(product, key, value)
    db.commit()
    return product

def delete_product(db: Session, product_id: int):
    product = db.query(Product).get(product_id)
    if product:
        db.delete(product)
        db.commit()
        return True
    return False

def get_product_by_id(db: Session, product_id: int):
    return db.query(Product).get(product_id)

def list_products(db: Session):
    return db.query(Product).all()
