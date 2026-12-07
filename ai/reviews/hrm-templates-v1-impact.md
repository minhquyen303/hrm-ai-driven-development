# Impact Analysis — Templates and Gates v1

Document ID: HRM-TEMPLATES-IMPACT-v1
Version: 1.0
Status: Draft — Pending Human Approval
Related Documents: ai/context/development-workflow.md; ai/rules/sdlc-rules.md; .agents/skills/*/SKILL.md

| Khía cạnh | Phân tích trước thay đổi |
| --- | --- |
| Nguồn | User xác định Context/Rules/Skills đã approve và yêu cầu 11 templates, Quality Gates, cập nhật Skills. Đây là quyền thay đổi rõ ràng cho task, không cấp quyền nghiệp vụ/deploy |
| Baseline | Sáu context, tám rules, AGENTS và 15 Skills. Giữ nguyên context/rules/routing và lịch sử approval |
| Thay đổi | Thêm templates/gates và mục tham chiếu trong Skills; không đổi trigger hoặc logic tám mục hiện có |
| Business/API/data/infra | Không ảnh hưởng runtime; không tài liệu nghiệp vụ, source, migration, CI hoặc AWS resource mới |
| Security | Không dữ liệu nhân viên thực tế, credential hoặc lệnh deployment |
| Traceability | ID/link/version theo quy ước hiện có; chưa áp chuẩn ID toàn dự án; bước chưa tạo ghi Pending |
| Rủi ro | Template bị hiểu như yêu cầu; gate trùng Rules; PASS bị hiểu là approval. Ghi placeholder, Rules làm nguồn, approval riêng |
| Kiểm chứng | Validator 15 Skills; metadata, links/anchors, mapping; review ngữ nghĩa và bảo toàn baseline |
| Reapproval | Đầu ra templates/gates và phần Skills cập nhật chờ Human Approval; không tự đồng bộ approval cũ |
| Phục hồi | Sửa draft theo review, không xóa/ghi đè thay đổi user hoặc sửa baseline ngoài task |

## Baseline SHA256 Skills trước sửa

| Artifact | SHA256 |
| --- | --- |
| analyze-change-request | 59A7BDC1EB8F4C6526F902EE6972E352D3B82F3C246D0DC6A0D14E6659095B92 |
| analyze-requirement | 27020EAD06C0747DF3847582D846443CE15404E93B328C7366B76A32D6F443D2 |
| create-bd | 709FD613C150226B9B7CA499A5A721E8822E5664C04F754C4DE203BE252AA21F |
| create-dd | A43F8D98DC0A0C15DB7F01FDBE7E588DD44DA4C4EB2EC833F95556C0CB5746ED |
| create-deployment-design | 4B1E4918856823F372B626E6E0563326C42292B7E4A46413EF5E949042E1FA87 |
| create-rd | BCC5ABC22DC244961FBC1D6FA2EA03A3E6030081400DA26119F0CE708E3351DB |
| create-test-case | 7BD902E2028EE6017C013AD54D568CC322E0B055BF8DF83992BF523B38767D6F |
| execute-test | 0B9779E7F91B3C609985C96243202AA14797517FC2F2E06714F966C0116154EF |
| implement-code | 8F676E43E46715137D4933EF22F4BB28F12C92271DFC315E555A07A4E560C9C7 |
| review-bd | 3405E52B1500D1450737D8B7288DBA13A1BE95F441CB19349B6E387C70D72E13 |
| review-code | CEDADB279DD95947F17C76405F6964808FE6CFC48D342DA052CA033A84BD0A16 |
| review-dd | E959B5911009DE88C658F5C13D29242685AF9BABF118899CA53D1943F086CD2E |
| review-deployment-design | 81954660DBF241AB5515EB95789F63D6817F1AABA264BF818CFFF9D2C7DE2E15 |
| review-rd | 4D6E93779642E33AD3A56BE23B57180205ABE241D925ADE6237E4B5A9732AC40 |
| review-test-case | ADEDB116D73C670E0D3DA367C8B67DEAFE3D45037D856EFB1AF4A1523A8D660F |
