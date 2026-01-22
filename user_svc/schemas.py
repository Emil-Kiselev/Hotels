from pydantic import BaseModel

class UserDto(BaseModel):
    email: str
    password: str

class UserDtoId(UserDto):
    id: int

class UserToken(BaseModel):
    user: UserDtoId
    access_token: str
    refresh_token: str