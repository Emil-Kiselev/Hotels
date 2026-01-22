from infrastructure.database import get_session
from infrastructure.dao.user_dao import UsersDao
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
async def user_dao_factory(session: AsyncSession = Depends(get_session)):
    return UsersDao(session)