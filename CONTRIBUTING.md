# Quy Chuẩn Kỹ Thuật & Quy Trình Git (Conventions v3.0)

## 1. Chiến lược Nhánh & Merge (Git Workflow)
- `main`: Nhánh production ổn định, chỉ nhận code qua Release từ `develop`.
- `develop`: Nhánh tích hợp chính xuyên suốt 6 giai đoạn phát triển.
- `feature/<số>-<tên-ngắn>`: Nhánh tự code cho từng Feature theo `ROADMAP.md` (tách từ `develop`, ví dụ: `feature/01-backend-base-and-api-skeleton`).
- `fix/<tên-lỗi>` / `hotfix/<tên-lỗi>`: Nhánh sửa lỗi.

### Quy trình làm việc cho mỗi Feature
1. Cập nhật nhánh tích hợp: `git checkout develop`
2. Tách nhánh mới: `git checkout -b feature/<số>-<tên-ngắn>`
3. Tự tay code từng phần nhỏ, kiểm tra bằng linter & unit test, rồi stage có chọn lọc: `git add <file>` hoặc `git add -p` (tránh `git add .` đưa nhầm `.env` hoặc dữ liệu nhạy cảm).
4. Commit theo chuẩn **Conventional Commits**: `<type>(<scope>): <mô tả ngắn>`
   - `type`: `feat`, `fix`, `refactor`, `perf`, `test`, `docs`, `chore`, `ci`, `build`.
   - Ví dụ: `feat(api): setup fastapi core config and standard error envelope`
5. Khi toàn bộ Test Cases nghiệm thu (DoD) của Feature đều pass 100%, merge vào `develop` với cờ `--no-ff` để giữ lịch sử phân nhánh rõ ràng:
   ```bash
   git checkout develop
   git merge --no-ff feature/<số>-<tên-ngắn> -m "Merge branch 'feature/<số>-<tên-ngắn>' into develop"
   ```
6. **CI-First Policy:** Khi đã kích hoạt GitHub Actions CI, bắt buộc xác nhận CI trên remote chạy xanh 100% trước khi bắt đầu nhánh Feature tiếp theo.

---

## 2. Quy ước Lập trình Backend (Python 3.11 + FastAPI)
- **Kiến trúc phân lớp một chiều:** `api → services → repositories → models` (`utils` và `core` dùng chung). Tuyệt đối không viết câu lệnh SQLAlchemy trực tiếp trong tầng `api/`.
- **Modern Type Hints:** Bắt buộc khai báo kiểu cho mọi hàm dùng cú pháp Python 3.11+ (`list[str]`, `dict[str, Any]`, `int | None` — không dùng `Optional`, `List`, `Dict` cũ).
- **Linter & Type Check:** Code phải pass đồng thời cả 3 lệnh:
  - `ruff check backend/`
  - `ruff format --check backend/`
  - `mypy backend/app/`
- **Bất biến Tài chính & Thời gian:**
  - Tiền tệ luôn là số nguyên đồng `int` / `BIGINT` (cấm `float`).
  - Ngày hóa đơn luôn là `datetime.date` theo giờ Việt Nam (`Asia/Ho_Chi_Minh`), không quy đổi UTC.
  - Chuẩn hóa văn bản sang Unicode `NFC` ngay ở đầu vào.

---

## 3. Quy ước Lập trình Frontend (`miniapp/` & `frontend/`)
- **Package Manager duy nhất:** Chỉ sử dụng **`pnpm`** cho cả `miniapp/` (Vite + React + Telegram Mini App SDK) và `frontend/` (Next.js 15). Không dùng `npm` hay `yarn`.
- **Type Safety & Validation:** TypeScript `strict: true`; validate form và dữ liệu biên bằng `Zod`; hiển thị tiền tệ thống nhất qua `Intl.NumberFormat('vi-VN')`.

---

## 4. Quy tắc Bảo mật Cốt lõi
- Mọi hàm truy vấn trong `repositories/` bắt buộc có điều kiện lọc `user_id` (trả `404 Not Found` khi không khớp để chống IDOR).
- Không hardcode API keys, Bot token hay tên model AI; đọc toàn bộ qua `settings` (`backend/app/core/config.py`).
- Strip toàn bộ EXIF/GPS của ảnh hóa đơn trước khi lưu trữ hoặc gửi lên Cloud OCR/LLM; không ghi nội dung hóa đơn hay PII ra log.
