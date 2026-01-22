from infrastructure.database import get_session
from infrastructure.dao.room_dao import RoomsDao
from infrastructure.dao.hotel_dao import HotelsDao
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
async def hotel_dao_factory(session: AsyncSession = Depends(get_session)):
    return HotelsDao(session)
async def room_dao_factory(session: AsyncSession = Depends(get_session)):
    return RoomsDao(session)