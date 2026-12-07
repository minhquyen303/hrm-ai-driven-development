# Impact Analysis — Compose verification continuation

| Metadata | Value |
| --- | --- |
| Document ID | SKEL-COMPOSE-IA-01 |
| Version | 1.0 |
| Status | Verification and scoped fixes authorized; output approval Pending |
| Related Documents | ../../docs/requirements/skeleton-baseline.md; ../../tests/integration/skeleton-cases.md; ../../tests/integration/skeleton-verification.md; skeleton-v1-code-review.md |

Nguồn: user đã reboot Windows, mở Docker và yêu cầu chạy Verify-Compose, build image, kiểm chứng volume/kết nối, tự sửa lỗi và cập nhật README/report. Không triển khai nghiệp vụ tiếp theo.

| Khía cạnh | Tác động / kiểm soát |
| --- | --- |
| Baseline | Skeleton plan v1, existing source, Compose, verification script và kết quả native trước reboot |
| Công việc | Build/chạy ba service local, kiểm tra actual nginx→backend→PostgreSQL, Flyway/schema/security, recreate db và xác minh named volume; browser tests trên Compose |
| Phạm vi sửa được phép | Chỉ lỗi làm skeleton/build/verification không đúng thiết kế đã duyệt; ghi evidence và re-test tương ứng, không đổi health contract hoặc business requirements |
| Dữ liệu | Volume local được giữ, không down -v/clean/reset/schema nghiệp vụ; chỉ metadata Flyway và dữ liệu tổng hợp khi cần |
| Security | Không đọc/in credentials; không docker inspect toàn bộ env hoặc compose config có giá trị secret; .env tiếp tục ignored |
| Runtime | Containers/images local, không AWS hoặc pipeline; có thể restart/recreate đúng service thuộc project để kiểm chứng |
| Docs | README, actual verification, traceability và re-review cập nhật theo kết quả; giữ lịch sử native/FAIL trước đây |
| Kiểm chứng | Script exit code, image IDs, trạng thái service, volume mount/identity và migration history trước/sau, real HTTP/browser, relevant tests nếu sửa |
| Phê duyệt | User cho phép thực hiện task và fixes; PASS không tự là Human Approval cho đầu ra hoặc cho phép nghiệp vụ tiếp theo |

## Baseline SHA256 trước sửa

| Artifact | SHA256 |
| --- | --- |
| infra/local/Verify-Compose.ps1 | 5ACEFFDFFBAE4D19044E8CC0A6181AB610A7396AED992E9C9891ACDFBA5EAB77 |
| backend/Dockerfile | 09937AE6EB08822DFDF9612402AAB939E141E1B06CA7F36850167857B1769CCF |
| frontend/Dockerfile | 8D191FFFE0E1D8539A9C98DD010299582D24CED2E8B78BF43AAEEFC7821DA141 |
| docker-compose.yml | 60BE21AB1E17F6735FC6C4FF49CC43116AF81579482BC2F3206E2519DAB817C5 |
| frontend/nginx.conf | 07D32B42C8DCE533CBE4B911CE380683EA5E8758F6186D3EDF20DE8D19AEBB83 |
| README.md | 84F7FD80102B028666E2F6C1B6152193D3F64B58B9940DDD2170C30A96A47128 |

## Verification hardening identified before modification

Affected ID: SKEL-TC-VOLUME / infra/local/Verify-Compose.ps1. Existing assertion only counts one V1 row after recreation; a newly initialized database could also satisfy that count. Proposed scoped fix: verify the mounted named-volume identity/creation metadata, record the existing migration installed_rank/version/checksum/installed_on signature, recreate db, assert a different container ID with the same volume and identical migration signature. No marker/business table or migration change is needed. Re-run the full script and browser tests after this improvement. User explicitly authorized verification fixes in the continuation request.

## Build failure and scoped correction

Affected ID: SKEL-TC-DOCKER / backend/Dockerfile. First actual Linux build failed Maven SHA256 validation. Official only-script wrapper at backend/mvnw lines178–182 changes ZIP to tar.gz when unzip is absent, while configured checksum is for ZIP. Fix: install unzip in the JDK build stage only, preserving the pinned Maven version/distribution SHA256 and official wrapper. Runtime image and application behavior stay unchanged. Rebuild both images and rerun verification; no checksum bypass or credential change.
