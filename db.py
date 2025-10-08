# db.py

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# ----------------------------------------------------------------
# 🎯 Configuration de la connexion à PostgreSQL
# Remplace les identifiants si besoin
# ----------------------------------------------------------------
DATABASE_URL = "postgresql://postgres:root@localhost:5432/inventary_manager"

# ----------------------------------------------------------------
# 🔌 Création de l'engine SQLAlchemy
# C'est ce qui gère la connexion au serveur PostgreSQL
# ----------------------------------------------------------------
engine = create_engine(
    DATABASE_URL,
    echo=True  # ← Affiche les requêtes SQL dans la console (utile pour débug)
)

# ----------------------------------------------------------------
# 🧠 SessionLocal est une fonction qui crée une session DB
# Tu peux faire : db = SessionLocal() dans ton code
# ----------------------------------------------------------------
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# ----------------------------------------------------------------
# 🧱 Base est la classe parente pour tous tes modèles (ORM)
# Exemple : class Product(Base): ...
# ----------------------------------------------------------------
Base = declarative_base()
