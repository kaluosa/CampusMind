from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


class BusinessException(Exception):
    def __init__(self, code: int = 400, message: str = "Business error", data: object | None = None):
        self.code = code
        self.message = message
        self.data = data
        super().__init__(message)


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(BusinessException)
    async def business_exception_handler(request: Request, exc: BusinessException):
        return JSONResponse(
            status_code=400,
            content={"code": exc.code, "message": exc.message, "data": exc.data},
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception):
        return JSONResponse(
            status_code=500,
            content={"code": 500, "message": str(exc), "data": None},
        )
