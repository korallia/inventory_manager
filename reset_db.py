from db import engine
from models import Base

Base.metadata.drop_all(bind=engine)  # Supprime toutes les tables
Base.metadata.create_all(bind=engine)  # Recrée les tables avec les nouvelles contraintes
