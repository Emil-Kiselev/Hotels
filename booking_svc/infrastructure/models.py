from infrastructure.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import INTEGER, DATE
from datetime import datetime
class Booking(Base):
    __tablename__ = "booking"
    id: Mapped[int] = mapped_column(INTEGER, primary_key=True)
    user_id: Mapped[int] = mapped_column(INTEGER)
    hotel_id: Mapped[int] = mapped_column(INTEGER)
class BookingDates(Base):
    __tablename__ = "booking_dates"
    id: Mapped[int] = mapped_column(INTEGER, primary_key=True)
    hotel_id: Mapped[int] = mapped_column(INTEGER)
    date: Mapped[datetime] = mapped_column(DATE)
