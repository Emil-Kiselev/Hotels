from fastapi import Request
from jwt import PyJWTError
from starlette.middleware.base import BaseHTTPMiddleware

from infrastructure.utils.token_svc import TokenService


class AuthMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, prefixes: list):
        super().__init__(app)
        self.prefixes = prefixes

    async def dispatch(self, request: Request, call_next):
        if request.method == 'OPTIONS':
            response = await call_next(request)
            return response

        if request.url.path in ["/docs", "/openapi.json", "/redoc"]:
            response = await call_next(request)
            return response
        print("here")
        if not any(request.url.path.startswith(prefix) for prefix in self.prefixes):
            response = await call_next(request)
            return response

        x_auth_token = request.headers.get("X-Auth-Token")
        print("x_auth")
        if not x_auth_token:
            raise Exception("No token")

        try:
            payload = await TokenService.decode_access_token(token=x_auth_token)
            request.state.user = payload

        except PyJWTError:
            raise Exception("Cannot decode token")

        response = await call_next(request)
        return response