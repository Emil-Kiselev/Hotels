from infrastructure.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import INTEGER
from sqlalchemy import String
class Hotels(Base):
    __tablename__ = "hotels"
    id: Mapped[int] = mapped_column(INTEGER, primary_key=True)
    hotel_id: Mapped[int] = mapped_column(INTEGER)
    name: Mapped[str] = mapped_column(String)
    description: Mapped[str] = mapped_column(String)
class Rooms(Base):
    __tablename__ = "rooms"
    id: Mapped[int] = mapped_column(INTEGER, primary_key=True)
    hotel_id: Mapped[int] = mapped_column(INTEGER)
    people: Mapped[int] = mapped_column(INTEGER)
    price: Mapped[int] = mapped_column(INTEGER)
