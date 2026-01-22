from infrastructure.models import Users
from schemas import UserDto, UserDtoId
from sqlalchemy.future import select
from sqlalchemy import text

class UsersDao():
    def __init__(self, session):
        self.session = session
    async def create_user(self, user: UserDto):
        user = Users(email = user.email, password = user.password)
        self.session.add(user)
        await self.session.commit()
        return user
    async def get_user(self, email: str) -> UserDtoId:
        result = await self.session.execute(select(Users).where(Users.email == email))
        scal = result.scalars().one()
        dto = UserDtoId(id = scal.id, email = scal.email, password = scal.password)
        return dto


