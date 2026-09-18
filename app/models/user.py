from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base

class User(Base):
    __tablename__ = "users"

    id:Mapped[int] = mapped_column(
        primary_key=True,
        index=True
        )
    name:Mapped[str] = mapped_column(
        String(100),
        nullable=False
        )
    email:Mapped[str] = mapped_column(
        String(225),
        index=True,
        nullable=False,
        unique=True
        )
    password_hash:Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )