from schemas import HotelDto
from infrastructure.models import Hotels, Rooms
from sqlalchemy import text

class HotelsDao():
    def __init__(self, session):
        self.session = session
    async def create_hotel(self, hotel: HotelDto):
        hotel = Hotels(hotel_id = hotel.hotel_id, name = hotel.name, description = hotel.description)
        self.session.add(hotel)
        await self.session.commit()
        return hotel

    async def get_all_hotels(self):
        result = await self.session.execute(text("SELECT * FROM hotels"))
        return result.all()