from fastapi import FastAPI, Depends, Request
from schemas import UserDto, UserToken
from infrastructure.dao.user_dao import UsersDao
from sqlalchemy.ext.asyncio import async_sessionmaker
from factories import user_dao_factory
from infrastructure.utils.token_svc import TokenService
from middleware import AuthMiddleware
from fastapi import Header
from typing_extensions import Annotated

TokenAnnotated = Annotated[
    str,
    Header(
        alias='X-Auth-Token',
    )
]

app = FastAPI()
app.add_middleware(
    AuthMiddleware,
    prefixes=[
        "/get_me"
    ]
)


@app.post("/register")
async def register(user: UserDto, user_dao: UsersDao = Depends(user_dao_factory)):
    user_dto = await user_dao.create_user(user)
    return user_dto

@app.post("/login")
async def login(user: UserDto, user_dao: UsersDao = Depends(user_dao_factory)):
    found_user = await user_dao.get_user(user.email)
    if not found_user or user.password != found_user.password:
        return "Password error"
    else:
        access_token = await TokenService.create_access_token(found_user)
        refresh_token = await TokenService.create_refresh_token(found_user)
        data = UserToken(user = found_user, access_token=access_token, refresh_token=refresh_token)
        return data
@app.post("/get_me")
async def get_user(request: Request, _: TokenAnnotated):
    return request.state.user

