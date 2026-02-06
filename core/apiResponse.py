from __future__ import annotations

from typing import Any, Generic, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    code: int = 200
    message: str = "success"
    data: T | None = None

    @staticmethod
    def ok(data: Any = None, message: str = "success", code: int = 200) -> "ApiResponse[Any]":
        return ApiResponse(code=code, message=message, data=data)

    @staticmethod
    def fail(message: str = "error", code: int = 400, data: Any = None) -> "ApiResponse[Any]":
        return ApiResponse(code=code, message=message, data=data)
