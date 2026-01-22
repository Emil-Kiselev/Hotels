from pydantic import BaseModel

class Hotel(BaseModel):
    name: str
    description: str
    price: float
    rating: float
class HotelDto(BaseModel):
    hotel_id: int
    name: str
    description: str

class RoomDto(BaseModel):
    hotel_id: int
    people: int
    price: float