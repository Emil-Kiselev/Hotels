from abc import ABC, abstractmethod
from schemas import BookingDto

class IBookingDao(ABC):
    @abstractmethod
    async def create_booking(self, booking: BookingDto):
        pass

    @abstractmethod
    async def get_all_bookings(self):
        pass
