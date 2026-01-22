from pydantic import BaseModel

class Book(BaseModel):
    name: str
    start_date: str
    end_date: str
    people: int
    hotel_id: int
    room_id: int
class BookingDto(BaseModel):
    user_id: int
    hotel_id: int
