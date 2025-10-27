"""SQLAlchemy models.

Import all models here so Alembic can detect them for autogenerate.

Example:
    from src.models.user import User
    from src.models.item import Item
"""

from src.database import Base

__all__ = ["Base"]