# Podstawa dla wszystkich modeli ORM.
# Używana jako wspólna baza do dziedziczenia przez modele SQLAlchemy.

from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass
