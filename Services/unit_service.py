from sqlalchemy.orm import Session
from models import Unit


def add_unit(db: Session, unit_data: dict):
    unit = Unit(**unit_data)
    db.add(unit)
    db.commit()
    db.refresh(unit)
    return unit

def update_unit(db: Session, unit_id: int, update_data: dict):
    product = db.query(Unit).get(unit_id)
    if not product:
        return None
    for key, value in update_data.items():
        setattr(product, key, value)
    db.commit()
    return product

def delete_unit(db: Session, unit_id: int):
    product = db.query(Unit).get(unit_id)
    if product:
        db.delete(product)
        db.commit()
        return True
    return False

def get_unit_by_id(db: Session, unit_id: int):
    return db.query(Unit).get(unit_id)

def list_units(db: Session):
    return db.query(Unit).all()
