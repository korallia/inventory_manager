from sqlalchemy import Column, Integer, String, Numeric, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Category(Base):
    __tablename__ = 'categories'

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)

    products = relationship("Product", back_populates="category")

class Unit(Base):
    __tablename__ = 'units'

    id = Column(Integer, primary_key=True)
    name = Column(String,unique=True, nullable=False)
    abbreviation = Column(String, unique=True, nullable=False)

    products = relationship("Product", back_populates="unit")

class Product(Base):
    __tablename__ = 'products'

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    category_id = Column(Integer, ForeignKey('categories.id'))
    unit_id = Column(Integer, ForeignKey('units.id'))
    available_quantity = Column(Numeric(10, 2), default=0)
    individual_cost = Column(Numeric(10, 2), default=0)

    category = relationship("Category", back_populates="products")
    unit = relationship("Unit", back_populates="products")
