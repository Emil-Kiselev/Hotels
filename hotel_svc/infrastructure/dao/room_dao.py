from schemas import RoomDto
from infrastructure.models import Hotels, Rooms
from sqlalchemy import text
class RoomsDao():
    def __init__(self, session):
        self.session = session
    async def create_room(self, room: RoomDto):
        room = Rooms(hotel_id = room.hotel_id, people = room.people, price = room.price)
        self.session.add(room)
        await self.session.commit()
        return room

    async def get_all_rooms(self):
        result = await self.session.execute(text("SELECT * FROM rooms"))
        return result.all()
    async def get_hotel_rooms(self, hotel_id):
        result = await self.session.execute(text(f"SELECT * FROM rooms where hotel_id = {hotel_id}"))
        return result.all()
    async def get_price(self, room_id, hotel_id):
        price = await self.session.execute(text(f'Select * FROM rooms where id = {room_id} and hotel_id = {hotel_id}'))
        return price.all()
