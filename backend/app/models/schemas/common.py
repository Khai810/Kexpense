"""Các kiểu dữ liệu và schema dùng chung toàn hệ thống."""

from typing import Annotated, Any

from pydantic import BaseModel, ConfigDict, Field

# Số nguyên đồng (VND >= 0): strict=True để từ chối cả float (50.0, 50.5), str ("50") và bool (True)
MoneyVND = Annotated[int, Field(strict=True, ge=0)]


class ErrorDetail(BaseModel):
    model_config = ConfigDict(extra="forbid")

    code: str
    message: str
    details: dict[str, Any] = Field(default_factory=dict)
    request_id: str


class ErrorEnvelope(BaseModel):
    model_config = ConfigDict(extra="forbid")

    error: ErrorDetail
