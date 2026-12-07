# Application Skeleton — Approved Technical Baseline

| Metadata | Value |
| --- | --- |
| Document ID | SKEL-BASE-01 |
| Version | 1.0 |
| Status | Plan approved in conversation; generated implementation/results pending review |
| Related Documents | ../../ai/reviews/skeleton-v1-impact.md; ../api/health.openapi.yaml; ../../tests/integration/skeleton-cases.md |

Bản ghi nội dung kỹ thuật trong implementation plan skeleton v1 đã được user trả lời “tôi đồng ý”. Không phải RD/BD/DD nghiệp vụ đã approve. Các mã sau chỉ dùng local cho skeleton và traceability, không áp quy ước ID toàn dự án.

| Requirement / AC | Design reference | Expected result |
| --- | --- | --- |
| SKEL-REQ-01 | SKEL-DES-FE | React/TS/Vite, Router, module D01–D05; trang HRM, build/lint/Vitest pass |
| SKEL-REQ-02 | SKEL-DES-BE | Java21/Boot3.5.16/Maven Wrapper, Web/JPA/Security/Validation/Postgres/Flyway/Actuator/JUnit; package domain, không business entities |
| SKEL-REQ-03 | SKEL-DES-DB | PostgreSQL17 qua Compose, named volume, env; Flyway V1 SELECT 1 thành công và không lặp sau restart; không bảng HRM |
| SKEL-REQ-04 | SKEL-DES-API | GET /api/health 200 status UP hoặc 503 status DOWN; frontend hiển thị Connected/Unavailable qua /api proxy |
| SKEL-REQ-05 | SKEL-DES-SEC | Chỉ GET health anonymous; endpoint khác bị chặn, không generated login/password hoặc JWT; không secret được track/copy vào image |
| SKEL-REQ-06 | SKEL-DES-LOCAL | Gitignore/env.example/Compose/Dockerfiles/README chạy local, không mất named volume khi recreate |

## Thiết kế kỹ thuật từ plan

- SKEL-DES-FE: frontend/src/app, pages, modules/{authentication,employee,organization,leave,workflow}, shared/api. Browser gọi relative /api/health, timeout, validate payload; Vite proxy tới 127.0.0.1:8080 cấu hình bằng API_PROXY_TARGET. Frontend container dùng nginx reverse proxy, SPA fallback chỉ cho UI.
- SKEL-DES-BE: package com.hrm gồm config, platform.health và năm domain; một Maven artifact. Health controller dùng Actuator aggregate health, db dependency; không lộ detail. Spring Security denyAll ngoài exact GET /api/health, không mở /actuator/health.
- SKEL-DES-DB: connection từ DB_HOST/PORT/NAME/USER/PASSWORD; Flyway PostgreSQL support, V1__verify_migration_pipeline.sql chỉ SELECT 1. hibernate ddl-auto=validate, không entity. DB image pin PostgreSQL17 minor, credentials không có mặc định hardcode.
- SKEL-DES-LOCAL: loopback ports mặc định 5173/8080/5432 cấu hình được; Compose database healthcheck, backend readiness, named volume. Dockerfiles multi-stage, backend runtime non-root, frontend nginx không nhận DB secret.

## Verification plan được chấp thuận

Build/frontend test/lint, Maven verify, PostgreSQL connection, Flyway history/no business table, security deny paths, browser Connected qua real proxy, Unavailable khi backend lỗi, named-volume persistence. Unit/build và kiểm tra tích hợp nằm trong công việc được user yêu cầu thực thi sau approve plan; không suy đó là Human Approval kết quả chưa có.

## Giới hạn

Không business logic, JWT login hoặc AWS. Chưa đặt business rule/permissions cho Admin/Manager/Employee. Dependency patch cụ thể được pin sau kiểm tra compatibility trong phạm vi scaffold. Code/Test output chờ Human Approval khi bàn giao.
