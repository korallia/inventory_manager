from sqlalchemy.orm import Session
from models import Category


def add_category(db: Session, category_data: dict):
    unit = Category(**category_data)
    db.add(unit)
    db.commit()
    db.refresh(unit)
    return unit

def update_category(db: Session, category_id: int, update_data: dict):
    product = db.query(Category).get(category_id)
    if not product:
        return None
    for key, value in update_data.items():
        setattr(product, key, value)
    db.commit()
    return product

def delete_category(db: Session, category_id: int):
    product = db.query(Category).get(category_id)
    if product:
        db.delete(product)
        db.commit()
        return True
    return False

def get_category_by_id(db: Session, category_id: int):
    return db.query(Category).get(category_id)

def list_categories(db: Session):
    return db.query(Category).all()
