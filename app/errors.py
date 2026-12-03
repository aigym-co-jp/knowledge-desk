"""エラーの応答の形をそろえる。

ルーターはこれまでどおり HTTPException を投げる。
ここで登録する例外ハンドラーが、本文を次の形に変える。

    {"error": {"code": "not_found", "message": "FAQ が見つかりません"}}
"""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

ERROR_CODES = {
    404: "not_found",
    405: "method_not_allowed",
}
DEFAULT_ERROR_CODE = "http_error"
FAQ_NOT_FOUND_MESSAGE = "FAQ が見つかりません"
VALIDATION_MESSAGE = "入力に不備があります"


def register_error_handlers(app: FastAPI) -> None:
    """アプリに、エラーの形をそろえる例外ハンドラーを登録する。"""

    @app.exception_handler(StarletteHTTPException)
    async def handle_http_error(
        request: Request, exc: StarletteHTTPException
    ) -> JSONResponse:
        code = ERROR_CODES.get(exc.status_code, DEFAULT_ERROR_CODE)
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": {"code": code, "message": str(exc.detail)}},
            headers=exc.headers,
        )

    @app.exception_handler(RequestValidationError)
    async def handle_validation_error(
        request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        details = [
            {
                "field": ".".join(str(part) for part in error["loc"]),
                "message": error["msg"],
            }
            for error in exc.errors()
        ]
        return JSONResponse(
            status_code=422,
            content={
                "error": {
                    "code": "validation_error",
                    "message": VALIDATION_MESSAGE,
                    "details": details,
                }
            },
        )
