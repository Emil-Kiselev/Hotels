import uuid
from datetime import datetime, timedelta, timezone
from typing import Dict
import jwt
from schemas import UserDtoId




class TokenService:

    @staticmethod
    async def create_access_token(user: UserDtoId) -> str:
        expire_delta = timedelta(minutes=1)
        payload = {
            "sub": str(user.id),
            "email": user.email,
            "iat": datetime.now(timezone.utc),
            "exp": datetime.now(timezone.utc) + expire_delta,
        }
        token = jwt.encode(
            payload, "123", algorithm="HS256"
        )

        return token

    @staticmethod
    async def decode_access_token(token: str) -> Dict[str, str]:
        try:
            payload = jwt.decode(
                token, "123", algorithms=["HS256"]
            )
            expire_time = datetime.fromtimestamp(payload["exp"]).replace(
                tzinfo=timezone.utc
            )
            if expire_time < datetime.now(timezone.utc):
                raise Exception
            return payload
        except jwt.ExpiredSignatureError:
            raise Exception
        except jwt.DecodeError:
            raise Exception

    @staticmethod
    async def create_refresh_token(user: UserDtoId) -> str:
        refresh_token_id = uuid.uuid4()
        expire_delta = timedelta(minutes=30)
        payload = {
            "sub": str(user.id),
            "email": user.email,
            "jti": str(refresh_token_id),
            "iat": datetime.now(timezone.utc),
            "exp": datetime.now(timezone.utc) + expire_delta,
        }
        token = jwt.encode(
            payload, "123", algorithm="HS256"
        )
        return token

    @staticmethod
    async def decode_refresh_token(token: str) -> Dict[str, str]:
        try:
            payload = jwt.decode(
                token, "123", algorithms=["HS256"]
            )
            expire_time = datetime.fromtimestamp(payload["exp"]).replace(
                tzinfo=timezone.utc
            )
            if expire_time < datetime.now(timezone.utc):
                raise Exception
            return payload
        except jwt.ExpiredSignatureError:
            raise Exception
        except jwt.DecodeError:
            raise Exception
