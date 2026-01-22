from fastapi import FastAPI, Depends
from schemas import RoomDto, HotelDto
from infrastructure.dao.hotel_dao import HotelsDao
from infrastructure.dao.room_dao import RoomsDao
from sqlalchemy.ext.asyncio import async_sessionmaker
from factories import hotel_dao_factory, room_dao_factory

app = FastAPI()


@app.post("/new_hotel")
async def new_booking(hotel: HotelDto, hotel_dao: HotelsDao = Depends(hotel_dao_factory)):
    hotel_dto = await hotel_dao.create_hotel(hotel)
    return hotel_dto

@app.post("/new_room")
async def new_room(room: RoomDto, room_dao: RoomsDao = Depends(room_dao_factory)):
    return await room_dao.create_room(room)

@app.get("/all_hotels")
async def prices(hotel_dao: HotelsDao = Depends(hotel_dao_factory)):
    hotels = await hotel_dao.get_all_hotels()
    print(hotels)
    return [hotel[2] for hotel in hotels]

@app.get("/all_rooms")
async def prices(room_dao: RoomsDao = Depends(room_dao_factory)):
    rooms = await room_dao.get_all_rooms()
    new_rooms = []
    for i in rooms:
        new_rooms.append({"id": i[0], "hotel_id": i[1], "people": i[2], "price":i[3]})
    return new_rooms

@app.get("/rooms/{hotel_id}")
async def hotel_rooms(hotel_id, room_dao: RoomsDao = Depends(room_dao_factory)):
    rooms = await room_dao.get_hotel_rooms(hotel_id)
    new_rooms = []
    for i in rooms:
        new_rooms.append({"id": i[0], "hotel_id": i[1], "people": i[2], "price": i[3]})
    return new_rooms

@app.get("/price/{hotel_id}/{room_id}")
async def price(hotel_id, room_id, room_dao: RoomsDao = Depends(room_dao_factory)):
    price = await room_dao.get_price(room_id, hotel_id)
    return price[0][3]