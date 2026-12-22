# Kexpense — Smart Personal Expense Tracker (Hybrid OCR & Telegram Mini App)

> **Hệ thống Quản lý Chi tiêu Cá nhân thông minh đa nền tảng: FastAPI + PostgreSQL 16 + Hybrid AI OCR (Google Cloud Vision & Gemini Flash) + Telegram Bot / Mini App + Next.js 15 Web Dashboard.**

---

## 1. Điểm nhấn Kiến trúc
- **Core Backend & Financial Engine:** FastAPI (Python 3.11 Async), SQLAlchemy 2.0 + PostgreSQL 16, tiền tệ số nguyên `BIGINT` (VND), thuật toán phân bổ chi phí món `Largest-Remainder` khớp tuyệt đối tổng hóa đơn có thuế/chiết khấu, cô lập dữ liệu đa người dùng.
- **Hybrid AI OCR Pipeline:**
  - *Tiền xử lý ảnh OpenCV Do-no-harm:* Tự động xoay EXIF, đọc ảnh HEIC, nắn nghiêng (`deskew`), nắn phối cảnh (`perspective`) và cân bằng tương phản (`CLAHE`).
  - *Lõi sơ cấp (Google Cloud Vision):* Tốc độ < 2s, chi phí thấp, kết hợp bộ bóc tách bảng tiếng Việt & thẩm định toán học V1–V7.
  - *Lõi dự phòng thông minh (Gemini Flash):* Structured JSON Output tự động cứu các hóa đơn nhăn/mờ/vỡ bảng và phân loại danh mục chi tiêu.
- **Trải nghiệm Đa kênh (Omnichannel):**
  1. **Telegram Bot & Telegram Mini App (`miniapp/`):** Nhắn nhanh `"ăn phở 50k"` hoặc chụp/gửi ảnh bill ngay trong Telegram, mở Mini App đối chiếu & xem tổng chi tháng tức thì không cần đăng ký mật khẩu.
  2. **Web Dashboard (`frontend/` - Next.js 15):** Giao diện Split-view màn hình lớn highlight tọa độ món hàng trên ảnh, biểu đồ phân tích tài chính chuyên sâu và xuất báo cáo Excel `.xlsx` / CSV.

---

## 2. Lộ trình Phát triển (6 Giai đoạn)
1. **Phase 01:** Backend Base, Cấu hình, Error Envelope & Khung REST API (`FastAPI`)
2. **Phase 02:** Cơ sở dữ liệu PostgreSQL 16, Dual-Auth (Telegram `initData` + JWT) & Bộ API Chi tiêu Nhập tay
3. **Phase 03:** Tích hợp Lõi AI / Hybrid OCR Pipeline (OpenCV + Google Vision + Gemini Flash) & API `/ocr/scan`
4. **Phase 04:** Telegram Bot Nhập Nhanh & Telegram Mini App (`Vite + React + TMA SDK`)
5. **Phase 05:** Web Application & Dashboard Phân tích (`Next.js 15 + Tailwind + Recharts`)
6. **Phase 06:** Bảo mật, Observability, Dockerization Toàn Hệ thống & CI/CD Pipeline

---

## 3. Tài liệu Hướng dẫn
- Quy chuẩn code & quy trình Git: [CONTRIBUTING.md](CONTRIBUTING.md)
