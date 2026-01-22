from schemas import BookingDto
from infrastructure.models import Booking
from infrastructure.dao.interfaces.i_booking_dao import IBookingDao

class BookingDao(IBookingDao):
    def __init__(self, session):
        self.session = session
    async def create_booking(self, booking: BookingDto):
        book = Booking(user_id = booking.user_id, hotel_id = booking.hotel_id)
        self.session.add(book)
        await self.session.commit()
        return booking

    async def get_all_bookings(self):
        result = self.session.execute("SELECT * FROM bookings")
        return result.all()