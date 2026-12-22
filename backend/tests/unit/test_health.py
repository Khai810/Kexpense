"""Unit tests nghiệm thu Phase 01: Health, Config, Error Envelope & DTO."""

from datetime import date

import pytest
from httpx import ASGITransport, AsyncClient
from pydantic import ValidationError

from backend.app.core.config import Settings
from backend.app.main import app
from backend.app.models.schemas.receipt import ReceiptCreate


@pytest.mark.asyncio
async def test_tc_01_01_health_check_and_request_id():
    """TC-01-01: GET /api/v1/health trả HTTP 200 kèm X-Request-ID."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/api/v1/health")

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "version" in data
    assert "X-Request-ID" in response.headers
    assert "X-Process-Time-Ms" in response.headers


def test_tc_01_02_production_settings_fail_fast():
    """TC-01-02: Production từ chối khởi động nếu SECRET_KEY ngắn hoặc DB localhost."""
    with pytest.raises(ValidationError, match="SECRET_KEY"):
        Settings(
            ENVIRONMENT="production",
            SECRET_KEY="too-short",
            DATABASE_URL="postgresql+asyncpg://user:pass@prod-db.internal:5432/kexpense",
        )

    with pytest.raises(ValidationError, match="localhost"):
        Settings(
            ENVIRONMENT="production",
            SECRET_KEY="a-very-long-and-secure-production-secret-key-32chars",
            DATABASE_URL="postgresql+asyncpg://postgres:postgres@localhost:5432/kexpense",
        )


@pytest.mark.asyncio
async def test_tc_01_03_error_envelope_format():
    """TC-01-03: Lỗi 404 trả đúng cấu trúc JSON Error Envelope."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/api/v1/khong-ton-tai")

    assert response.status_code == 404
    body = response.json()
    assert "error" in body
    assert body["error"]["code"] == "NOT_FOUND"
    assert body["error"]["request_id"] == response.headers["X-Request-ID"]


@pytest.mark.parametrize("bad_amount", [-1000, 50000.0, 50000.5, True, "50000"])
def test_tc_01_04_receipt_dto_rejects_invalid_money(bad_amount):
    """TC-01-04: DTO từ chối số tiền âm, float, bool hoặc chuỗi."""
    with pytest.raises(ValidationError):
        ReceiptCreate(
            merchant_name="Highlands Coffee",
            invoice_date=date(2026, 12, 22),
            total_amount=bad_amount,
        )
