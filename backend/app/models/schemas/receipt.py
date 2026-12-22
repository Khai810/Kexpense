"""DTO schemas cho hóa đơn và từng dòng mặt hàng."""

from datetime import date, datetime, time
from decimal import Decimal
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from backend.app.models.schemas.common import MoneyVND


class ReceiptItemBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    line_no: int = Field(ge=1)
    name: str = Field(min_length=1, max_length=255)
    quantity: Decimal = Field(default=Decimal("1"), gt=0, le=9999)
    unit: str | None = Field(default=None, max_length=50)
    unit_price: MoneyVND | None = None
    line_total: MoneyVND
    category_id: UUID | None = None


class ReceiptItemCreate(ReceiptItemBase):
    pass


class ReceiptItemRead(ReceiptItemBase):
    model_config = ConfigDict(from_attributes=True, extra="forbid")

    id: UUID
    allocated_amount: MoneyVND


class ReceiptBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    merchant_name: str = Field(min_length=1, max_length=255)
    invoice_date: date  # DATE theo giờ Việt Nam (Asia/Ho_Chi_Minh), không đổi UTC (ADR-005)
    invoice_time: time | None = None
    subtotal: MoneyVND | None = None
    discount: MoneyVND = 0
    tax_amount: MoneyVND | None = None
    service_charge: MoneyVND = 0
    total_amount: MoneyVND
    payment_method: str | None = Field(default=None, max_length=50)
    source: Literal["ocr", "manual", "telegram_chat"] = "manual"


class ReceiptCreate(ReceiptBase):
    items: list[ReceiptItemCreate] = Field(default_factory=list)


class ReceiptRead(ReceiptBase):
    model_config = ConfigDict(from_attributes=True, extra="forbid")

    id: UUID
    user_id: UUID
    currency: Literal["VND"] = "VND"
    status: Literal["draft", "confirmed"] = "confirmed"
    items: list[ReceiptItemRead] = Field(default_factory=list)
    created_at: datetime
    updated_at: datetime
