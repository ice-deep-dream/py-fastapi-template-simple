from fastapi import APIRouter, Path

from core.apiResponse import ApiResponse
from .model import MessageData

router = APIRouter(tags=["健康检查"])


@router.get(
    "/",
    response_model=ApiResponse[MessageData],
    summary="根路径示例",
    description="用于验证服务已启动，以及统一响应结构（code/message/data）是否生效。",
)
async def root() -> ApiResponse[MessageData]:
    return ApiResponse.ok(data=MessageData(message="Hello World"))


@router.get(
    "/hello/{name}",
    response_model=ApiResponse[MessageData],
    summary="打招呼8",
    description="传入姓名，返回打招呼信息（演示路径参数与响应模型）。",
)
async def sayHello(
    name: str = Path(..., description="姓名（路径参数）"),
) -> ApiResponse[MessageData]:
    return ApiResponse.ok(data=MessageData(message=f"Hello {name}"))
