from schemas import Book, BookingDto
from infrastructure.dao.interfaces.i_booking_dao import IBookingDao

class BookingService:
    def __init__(self, booking_dao: IBookingDao):
        self.booking_dao = booking_dao

    async def book_hotel(self, book: Book, user_id: int):
        dto = BookingDto(user_id=user_id, hotel_id=book.hotel_id)
        return await self.booking_dao.create_booking(dto)

    async def list_bookings(self):
        return await self.booking_dao.get_all_bookings()