from infrastructure.database import get_session
from infrastructure.dao.booking_dao import BookingDao
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
async def booking_dao_factory(session: AsyncSession = Depends(get_session)):
    return BookingDao(session)
