from fastapi import FastAPI, Depends
from schemas import Book, BookingDto
from infrastructure.dao.booking_dao import BookingDao
from sqlalchemy.ext.asyncio import async_sessionmaker
from factories import booking_dao_factory
from fastapi import Header
from typing_extensions import Annotated
import aiohttp
from abc import ABC, abstractmethod
from services.booking_service import BookingService
from infrastructure.client.api_client import ApiClient
from typing import Any
from infrastructure.utils.producer import send_one
TokenAnnotated = Annotated[
    str,
    Header(
        alias='X-Auth-Token',
    )
]
async def get_booking_service(dao=Depends(booking_dao_factory)):
    return BookingService(dao)

app = FastAPI()
@app.post("/new_booking")
async def new_booking(book: Book, token: TokenAnnotated, service: BookingService = Depends(get_booking_service), user: Any|None  = Depends(ApiClient)):
    data = await user.get_user(token)
    data2 = await user.get_price(book.room_id, book.hotel_id)
    booking = await service.book_hotel(book, user_id=data["sub"])
    message = {"room_id": book.room_id, "price": data2, "email": data["email"]}
    await send_one(message)
    return {"booking": booking, "price": data2}



@app.get("/free_dates")
async def prices(booking_dao: BookingDao = Depends(booking_dao_factory)):
    bookings = booking_dao.get_all_bookings()
    return [booking.dict() for booking in bookings]



