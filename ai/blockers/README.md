# Blocker Storage Directory — HRM

## Mục đích

Thư mục này lưu trữ các **Blocker Report** được tạo khi AI Agent gặp vấn đề bị mắc kẹt (stuck issue) vượt quá **Execution Timebox 180 giây** không có tiến triển đáng kể (Meaningful Progress), hoặc khi Early Loop Detection phát hiện vòng lặp thất bại.

Mỗi blocker là một file Markdown riêng biệt, không bao giờ ghi đè file cũ.

---

## Điều kiện tạo Blocker Report

Theo `ai/rules/global/ai-governance-rules.md`:

- **GLOBAL-AI-16**: Task thực thi quá 180 giây (3 phút) không có Meaningful Progress → BẮT BUỘC tạo Blocker Report.
- **GLOBAL-AI-18**: Early Loop Detection phát hiện:
  - Cùng thao tác thất bại 2 lần liên tiếp không có thông tin mới.
  - Cùng reasoning lặp 3 lần.
  - Tool calling không được thực thi.
  - Không có thay đổi thực tế đối với file cần chỉnh sửa.
  - Dependency hoặc permission chặn việc tiếp tục.
- **GLOBAL-AI-19**: Khi dừng do timebox/loop/error → BẮT BUỘC tạo report theo template.

---

## Quy tắc đặt tên

```
BLOCKER-YYYYMMDD-NNN.md
```

- `YYYYMMDD`: Ngày tạo (UTC+7 hoặc ghi rõ múi giờ).
- `NNN`: Số thứ tự trong ngày (001, 002, 003...).

Ví dụ: `BLOCKER-20261207-001.md`

---

## Tham chiếu Template & Rule

| Artifact | Đường dẫn |
|---|---|
| Blocker Report Template | `ai/templates/blocker-report-template.md` (v1.0, Approved) |
| Execution Timebox Rule | `ai/rules/global/ai-governance-rules.md` — GLOBAL-AI-16 đến GLOBAL-AI-25 (v1.3, Approved) |
| AGENTS.md Execution Control | `AGENTS.md` — Section "Execution Control (Global AI Governance)" |

---

## Quy trình cập nhật trạng thái (Lifecycle)

Mỗi Blocker Report có trường **Status** với luồng bắt buộc:

```
OPEN
   ↓ (AI bắt đầu điều tra)
INVESTIGATING
   ↓ (Timebox hết / Loop detected / Blocker được tạo)
WAITING_HUMAN
   ↓ (Human cung cấp giải pháp / hướng xử lý)
RESOLVED
   ↓ (AI verify fix, cập nhật evidence)
[closed - lưu lịch sử, KHÔNG xóa file]
```

Hoặc có thể chuyển sang `DEFERRED` nếu Human quyết định hoãn.

**Quan trọng**: Khi lỗi được giải quyết, cập nhật **CHÍNH file blocker đó** với:
- Verified Root Cause
- Solution applied
- Verification evidence (test run, log, diff)
- Resolution History entries

**KHÔNG xóa lịch sử blocker** — giữ để tra cứu và học hỏi.

---

## Bảo mật & Thông tin nhạy cảm

- **TUYỆT ĐỐI KHÔNG** ghi secrets, password, token, API key, connection string, hoặc dữ liệu nhân viên thực tế vào Blocker Report.
- Error Message (Section 2) phải được **mask** giá trị nhạy cảm trước khi lưu.
- Tham chiếu `security-rules.md` GLOBAL-SEC-01: "Khi phát hiện secret/real data trong artifact: 즉시 báo Human, không log giá trị thật, mask evidence, dừng task."

---

## Git Tracking

File `README.md` này đảm bảo thư mục `ai/blockers/` được Git theo dõi (tracked) ngay cả khi chưa có blocker nào.

---

*Cập nhật: 2026-12-07 — Phê duyệt kèm Execution Timebox & Blocker Reporting Baseline.*