# Rule Review Findings — HRM SDLC Rules

**Review ID:** REVIEW-RULES-v1.0  
**Version:** 1.0  
**Status:** **INVALIDATED** — Review used legacy flat rules (ai/rules/ root) instead of official global/ + phases/ structure  
**Owner:** AI Independent Reviewer  
**Date:** 2026-12-06 UTC+7  
**Invalidation Date:** 2026-12-06 UTC+7  
**Invalidation Reason:** Review executed on 10 legacy files with encoding corruption (mojibake), not on the 17 official rules in ai/rules/global/ (8) + ai/rules/phases/ (8) + README.md (1) which were Human Approved for AI Review on 2026-12-06 14:30 UTC+7.  

---

## Executive Summary (to be completed after STEP 2)

| Review Group | PASS | FAIL | PENDING | N/A | Result |
|---|---|---|---|---|---|
| A: Structure & Usability | 1 | 3 | 1 | 0 | **FAIL** |
| B: AI Governance | 5 | 1 | 0 | 0 | **FAIL** |
| C: Documentation | 3 | 1 | 0 | 0 | **FAIL** |
| D: Architecture & Security | 3 | 2 | 0 | 0 | **FAIL** |
| E: Requirement & RD | 5 | 0 | 0 | 0 | **PASS** |
| F: Basic Design | 5 | 1 | 0 | 0 | **FAIL** |
| G: Detailed Design | 0 | 5 | 0 | 0 | **FAIL** |
| H: Coding | 4 | 1 | 0 | 0 | **FAIL** |
| I: Testing | 5 | 0 | 0 | 0 | **PASS** |
| J: Git, Deployment & Change | 4 | 2 | 0 | 0 | **FAIL** |
| K: Review & Practical Validation | 2 | 3 | 0 | 0 | **FAIL** |
| **Missing File Gaps** | 0 | 9 | 0 | 0 | **FAIL** |

**Overall:** **FAIL** — 9 Critical/Major findings (missing DD rules, missing global rules, missing review rules, no Rule ID structure, no verification methods, gaps in architecture/security, gaps in deployment/change management); Scenario Validation: 5 PASS, 1 PARTIAL| Check ID | Criterion | Result | Evidence | Comment |
|---|---|---|---|---|
| RULE-R01 | ﾄ雪ｺｧy ﾄ黛ｻｧ file theo Creation Plan | **FAIL** | README claims 17 files (global/ + phases/), only 11 exist | 7 missing files: ai-governance, architecture, change-management, rd-rules, dd-rules, deployment-rules, review-rules |
| RULE-R02 | Phﾃ｢n chia Global Rules vﾃ Phase-Specific Rules h盻｣p lﾃｽ | **FAIL** | Files flat in ai/rules/, no global/phases subdirs as described | README structure not implemented; basic-design-rules.md is Phase but named differently |
| RULE-R03 | Cﾃｳ Rule ID, ph蘯｡m vi, Level, Reason vﾃ Verification Method | **FAIL** | No Rule IDs (e.g., GLOBAL-PROJ-01), no Level, no Verification Method in any rule file | Rules are prose bullets without structured metadata |
| RULE-R04 | Rules rﾃｵ rﾃng, cﾃｳ kh蘯｣ nﾄハg th盻ｱc hi盻㌻ vﾃ ki盻ノ ch盻ｩng | **PASS** | Rules are readable, actionable, Vietnamese + English terms | Good clarity, but lack verification methods |
| RULE-R05 | Khﾃｴng trﾃｹng l蘯ｷp, mﾃ｢u thu蘯ｫn ho蘯ｷc quy ﾄ黛ｻ杵h quﾃ｡ m盻ｩc c蘯ｧn thi蘯ｿt | **PENDING** | Need cross-file analysis for conflicts | Some overlap between project-rules/sdlc-rules/documentation-rules; requires detailed check |

### Group B: AI Governance (6 Criteria)

| Check ID | Criterion | Result | Evidence | Comment |
|---|---|---|---|---|
| RULE-R06 | AI ph蘯｣i ﾄ黛ｻ皇 ﾄ妥ｺng ngu盻渡 ﾄ黛ｺｧu vﾃo | **PASS** | project-rules.md ﾂｧ1: "Ngu盻渡 ph蘯｡m vi/stack/ki蘯ｿn trﾃｺc lﾃ ai/context/ vﾃ artifact ﾄ柁ｰ盻｣c duy盻㏄"; sdlc-rules.md ﾂｧ1: "Th盻ｱc hi盻㌻ theo ai/context/development-workflow.md" | Clear source references |
| RULE-R07 | AI khﾃｴng t盻ｱ b盻・sung ho蘯ｷc thay ﾄ黛ｻ品 nghi盻㎝ v盻･ | **PASS** | project-rules.md ﾂｧ5: "cﾃ｡c rule chuyﾃｪn ﾄ黛ｻ・khﾃｴng ﾄ柁ｰ盻｣c t盻ｱ quy蘯ｿt ﾄ黛ｻ杵h business requirement cﾃｲn thi蘯ｿu"; requirement-rules.md ﾂｧ2.2: "Khﾃｴng t盻ｱ suy ﾄ双ﾃ｡n" | Explicit anti-guessing rules |
| RULE-R08 | Cﾃｳ cﾆ｡ ch蘯ｿ Q&A vﾃ x盻ｭ lﾃｽ thﾃｴng tin mﾃ｢u thu蘯ｫn | **PASS** | sdlc-rules.md ﾂｧQ&A: full Q&A process; requirement-rules.md ﾂｧ4: detailed Q&A structure with 11 fields, status rules | Comprehensive Q&A mechanism |
| RULE-R09 | AI khﾃｴng ch盻穎h s盻ｭa ngoﾃi ph蘯｡m vi | **PASS** | project-rules.md ﾂｧ8: "Ch盻・thay ﾄ黛ｻ品 trong ph蘯｡m vi task ﾄ柁ｰ盻｣c giao"; git-rules.md ﾂｧ1: "gi盻ｯ nguyﾃｪn thay ﾄ黛ｻ品 cﾃｳ s蘯ｵn c盻ｧa user" | Scope control present |
| RULE-R10 | Cﾃｳ Human Approval vﾃ cﾆ｡ ch蘯ｿ d盻ｫng | **PASS** | sdlc-rules.md ﾂｧGate: "M盻擁 cﾃｴng ﾄ双蘯｡n cﾃｳ AI Review r盻妬 Human Approval"; ﾂｧApproval: "Approval c蘯ｧn ngﾆｰ盻拱 duy盻㏄... Thi蘯ｿu b蘯ｱng ch盻ｩng thﾃｬ Pending" | Human Approval gate + stop mechanism |
| RULE-R11 | AI khﾃｴng t盻ｱ phﾃｪ duy盻㏄ ho蘯ｷc t蘯｡o b蘯ｱng ch盻ｩng gi蘯｣ | **FAIL** | No explicit rule prohibiting AI from faking approval evidence; sdlc-rules.md ﾂｧ11 says "AI Review, CI thﾃnh cﾃｴng ho蘯ｷc im l蘯ｷng khﾃｴng ph蘯｣i Human Approval" but no anti-fabrication rule | Gap: needs explicit "AI khﾃｴng ﾄ柁ｰ盻｣c b盻蟻 thﾃｴng tin approval/fake evidence" |

### Group C: Documentation (4 Criteria)

| Check ID | Criterion | Result | Evidence | Comment |
|---|---|---|---|---|
| RULE-R12 | Tuﾃ｢n th盻ｧ Template vﾃ Human-Readable | **PASS** | All rule files use Markdown tables, Vietnamese prose, English terms; follow documentation-rules.md ﾂｧ1, ﾂｧ5 | Human-readable format maintained |
| RULE-R13 | Cﾃｳ Version, Status, Source vﾃ Traceability | **FAIL** | Frontmatter has Version/Status but no Source, no Traceability fields; README has traceability table but rule files don't | Missing Source, Traceability in rule frontmatter |
| RULE-R14 | Phﾃ｢n bi盻㏄ Approved, Pending, Proposed vﾃ N/A | **PASS** | documentation-rules.md ﾂｧ7: "Phﾃ｢n bi盻㏄ thﾃｴng tin xﾃ｡c nh蘯ｭn, ﾄ黛ｻ・xu蘯･t vﾃ cﾃ｢u h盻淑 chﾆｰa rﾃｵ"; requirement-rules.md ﾂｧ1.1 step 6: Confirmed/Proposed/Open | Status classification present |
| RULE-R15 | Phﾃ｢n ﾄ黛ｻ杵h ﾄ妥ｺng trﾃ｡ch nhi盻㍊ RD, BD vﾃ DD | **FAIL** | No dd-rules.md exists; basic-design-rules.md ﾂｧ13-ﾂｧ17 define BD boundary but DD rules missing; responsibility split incomplete | DD phase rules entirely missing |

### Group D: Architecture & Security (5 Criteria)

| Check ID | Criterion | Result | Evidence | Comment |
|---|---|---|---|---|
| RULE-R16 | Tuﾃ｢n th盻ｧ Architecture vﾃ Technology Stack | **FAIL** | architecture-rules.md MISSING (GAP-002); project-rules.md ﾂｧ3 references "Modular Monolith, REST API, monorepo, PostgreSQL" but no architecture rules file to enforce | Critical gap: no architecture governance rules |
| RULE-R17 | Cﾃｳ ranh gi盻嬖 Domain vﾃ ki盻ノ soﾃ｡t dependency | **PASS** | project-rules.md ﾂｧ2: "Ph蘯｡m vi hi盻㌻ cﾃｳ D01窶泥05... Khﾃｴng suy quy盻］ ho蘯ｷc use case"; coding-rules.md ﾂｧ7: "Gi盻ｯ code theo domain... khﾃｴng t盻ｱ thﾃｪm microservice, framework, shared model" | Domain boundaries defined |
| RULE-R18 | Cﾃｳ quy ﾄ黛ｻ杵h Authentication, Authorization vﾃ Data Scope | **PASS** | security-rules.md ﾂｧ8-ﾂｧ9: "Spring Security + JWT... Authorization ph蘯｣i ki盻ノ tra phﾃｭa backend theo quy盻］ vﾃ ph蘯｡m vi tﾃi nguyﾃｪn ﾄ妥｣ duy盻㏄"; project-rules.md ﾂｧ2: "vai trﾃｲ Admin, Manager, Employee... Data Scope Rules: Admin=all, Manager=managed, Employee=self" | AuthZ/Data Scope well-defined |
| RULE-R19 | Cﾃｳ quy ﾄ黛ｻ杵h b蘯｣o v盻・secret, log vﾃ d盻ｯ li盻㎡ gi蘯｣ l蘯ｭp | **PASS** | security-rules.md ﾂｧ1-ﾂｧ3, ﾂｧ6, ﾂｧ10: no hardcode, no log secret, no real employee data, synthetic only | Comprehensive secret/data protection |
| RULE-R20 | Cﾃｳ quy ﾄ黛ｻ杵h Validation, Database vﾃ ki盻ノ soﾃ｡t quy盻］ t盻訴 thi盻ブ | **FAIL** | database-rules.md exists but no validation rules file; security-rules.md ﾂｧ11 mentions "review quy盻］ t盻訴 thi盻ブ" for CI/CD but no least-privilege rule for code/runtime | Gap: least privilege enforcement for runtime/code not explicit |

### Group E: Requirement & RD (5 Criteria)

| Check ID | Criterion | Result | Evidence | Comment |
|---|---|---|---|---|
| RULE-R21 | Gi盻ｯ nguyﾃｪn yﾃｪu c蘯ｧu g盻祖 vﾃ ngu盻渡 | **PASS** | requirement-rules.md ﾂｧ1.1 step 5: "Ghi ngu盻渡 evidence"; ﾂｧ1.2: 5 types with source tracking; ﾂｧ7.2: traceability backward to REQ/QA | Source preservation enforced |
| RULE-R22 | Cﾃｳ cﾆ｡ ch蘯ｿ phﾃ｡t hi盻㌻ thi蘯ｿu sﾃｳt vﾃ t蘯｡o Q&A | **PASS** | requirement-rules.md ﾂｧ2.1: 12-point detection checklist; ﾂｧ2.2: "Thi蘯ｿu/Mﾆ｡ h盻・竊・T蘯｡o Q&A... d盻ｫng ph蘯ｧn ph盻･ thu盻冂" | Comprehensive detection + Q&A trigger |
| RULE-R23 | RD t蘯ｭp trung vﾃo yﾃｪu c蘯ｧu nghi盻㎝ v盻･ | **PASS** | requirement-rules.md ﾂｧ3: Use Case structure with business purpose, actor, flow, BR; ﾂｧ8: Design Boundary table explicitly prohibits technical design in RD | Business-first focus enforced |
| RULE-R24 | Yﾃｪu c蘯ｧu vﾃ Acceptance Criteria cﾃｳ th盻・ki盻ノ ch盻ｩng | **PASS** | requirement-rules.md ﾂｧ5.3: AC format Given/When/Then or Measurable; ﾂｧ5.4: NFR with measurable target; ﾂｧ7.2: "M盻絞 NFR cﾃｳ tiﾃｪu chﾃｭ ﾄ双" | Verifiable AC/NFR required |
| RULE-R25 | RD ﾄ黛ｻｧ ﾄ黛ｺｧu vﾃo cho BD, khﾃｴng t盻ｱ quy蘯ｿt ﾄ黛ｻ杵h nghi盻㎝ v盻･ | **PASS** | requirement-rules.md ﾂｧ5.10: "Sufficient for BD... N蘯ｿu thi蘯ｿu 竊・Q&A 竊・block BD"; ﾂｧ8: Design Boundary prohibits technical decisions in RD | BD readiness gate + no business decisions in RD |

### Group F: Basic Design (6 Criteria)

| Check ID | Criterion | Result | Evidence | Comment |
|---|---|---|---|---|
| RULE-R26 | BD ph蘯｣i d盻ｱa trﾃｪn RD ﾄ妥｣ duy盻㏄ | **PASS** | basic-design-rules.md ﾂｧ1: "Assign stable function IDs and trace each to approved upstream IDs"; ﾂｧ7: "Do not start DD until the exact BD revision has AI Review PASS and Human Approval" | Upstream approval prerequisite explicit |
| RULE-R27 | ﾆｯu tiﾃｪn nghi盻㎝ v盻･ vﾃ gﾃｳc nhﾃｬn ngﾆｰ盻拱 dﾃｹng | **PASS** | basic-design-rules.md ﾂｧ2-ﾂｧ3: "Write for business and technical readers: business first, human-readable language... Separate Confirmed, Proposal and unresolved Q&A" | Business-first, human-readable explicit |
| RULE-R28 | Cﾃｳ quy ﾄ黛ｻ杵h Business Flow vﾃ Screen Design | **PASS** | basic-design-rules.md ﾂｧ2: "For every function document purpose, actor, preconditions, screen when applicable, inputs/outputs, processing flow..." | Flow + Screen required |
| RULE-R29 | Cﾃｳ quy ﾄ黛ｻ杵h Validation, Permission vﾃ Data Scope | **PASS** | basic-design-rules.md ﾂｧ2: "business rules, exception flow, data processing, authorization intent"; bd-review-checklist.md Categories 7, 11 cover Validation, AuthZ, Data Scope | Covered in rules + checklist |
| RULE-R30 | Cﾃｳ quy ﾄ黛ｻ杵h Data Design, API, Integration vﾃ Error Handling | **PASS** | basic-design-rules.md ﾂｧ2: "data processing... high-level API/security boundaries"; bd-review-checklist.md Categories 9, 10, 8 cover Data, API, Error Handling | Covered in rules + checklist |
| RULE-R31 | BD ﾄ黛ｻｧ ﾄ黛ｺｧu vﾃo cho DD vﾃ khﾃｴng bi蘯ｿn thﾃnh thi蘯ｿt k蘯ｿ k盻ｹ thu蘯ｭt thu蘯ｧn tﾃｺy | **FAIL** | basic-design-rules.md ﾂｧ15 (Design Boundary) lists 10 prohibited items but DD rules file MISSING (GAP-005) 窶・cannot verify DD readiness without DD rules | Critical: DD rules missing, boundary unverifiable |

### Group G: Detailed Design (5 Criteria)

| Check ID | Criterion | Result | Evidence | Comment |
|---|---|---|---|---|
| RULE-R32 | DD nh蘯･t quﾃ｡n v盻嬖 RD vﾃ BD | **FAIL** | dd-rules.md MISSING (GAP-005); no rules to enforce RD/BD consistency in DD phase | Critical gap: no DD governance |
| RULE-R33 | Cﾃｳ quy ﾄ黛ｻ杵h Component, Processing Logic vﾃ Exception | **FAIL** | dd-rules.md MISSING; coding-rules.md ﾂｧ5 mentions "X盻ｭ lﾃｽ input, l盻擁, quy盻］ vﾃ transaction theo DD/OpenAPI" but DD rules don't exist | DD component/logic rules absent |
| RULE-R34 | Cﾃｳ quy ﾄ黛ｻ杵h API, Database, Transaction vﾃ Migration | **FAIL** | dd-rules.md MISSING; database-rules.md covers migration but not DD-level API/DB/transaction design rules | API/DB/transaction design rules absent |
| RULE-R35 | Cﾃｳ quy ﾄ黛ｻ杵h Frontend, Security vﾃ Logging | **FAIL** | dd-rules.md MISSING; coding-rules.md ﾂｧ11 mentions observability but no DD-level frontend/security/logging design rules | Frontend/security/logging design rules absent |
| RULE-R36 | DD ﾄ黛ｻｧ thﾃｴng tin tri盻ハ khai code, khﾃｴng t盻ｱ thay ﾄ黛ｻ品 nghi盻㎝ v盻･ | **FAIL** | dd-rules.md MISSING; coding-rules.md ﾂｧ5 says "theo DD/OpenAPI" but no DD rules to define what DD must contain | Code readiness from DD unverifiable |

### Group H: Coding (5 Criteria)

| Check ID | Criterion | Result | Evidence | Comment |
|---|---|---|---|---|
| RULE-R37 | Code tuﾃ｢n th盻ｧ thi蘯ｿt k蘯ｿ ﾄ妥｣ duy盻㏄ | **PASS** | coding-rules.md ﾂｧ1: "Trﾆｰ盻嫩 code/scaffold, ki盻ノ tra RD, BD, DD vﾃ h盻｣p ﾄ黛ｻ渡g API liﾃｪn quan ﾄ妥｣ ﾄ柁ｰ盻｣c duy盻㏄... N蘯ｿu thi蘯ｿu thﾃｬ t蘯｡o Q&A" | Upstream approval check required |
| RULE-R38 | Coding Rules phﾃｹ h盻｣p Backend vﾃ Frontend | **PASS** | coding-rules.md doesn't specify backend/frontend separately but coding-standard-template.md ﾂｧ1.1-1.2 covers both; rules reference template | Adequate via template reference |
| RULE-R39 | Cﾃｳ quy ﾄ黛ｻ杵h Naming, Type Safety vﾃ Maintainability | **PASS** | coding-rules.md ﾂｧ4: "Thay ﾄ黛ｻ品 nh盻・ ﾄ妥ｺng ph蘯｡m vi; dﾃｹng tﾃｪn rﾃｵ nghﾄｩa vﾃ quy ﾆｰ盻嫩 hi盻㌻ cﾃｳ"; coding-standard-template.md ﾂｧ3 has detailed naming conventions | Naming conventions defined |
| RULE-R40 | Cﾃｳ quy ﾄ黛ｻ杵h Validation, Security vﾃ Error Handling | **PASS** | coding-rules.md ﾂｧ5: "X盻ｭ lﾃｽ input, l盻擁, quy盻］ vﾃ transaction theo DD/OpenAPI; khﾃｴng thﾃｪm giﾃ｡ tr盻・m蘯ｷc ﾄ黛ｻ杵h mang ﾃｽ nghﾄｩa nghi盻㎝ v盻･"; security-rules.md ﾂｧ10: "Validate input vﾃ b蘯｣o v盻・truy v蘯･n theo thi蘯ｿt k蘯ｿ" | Validation/security/error handling covered |
| RULE-R41 | Ki盻ノ soﾃ｡t dependency, refactor, build vﾃ test failure | **FAIL** | coding-rules.md ﾂｧ7: "Ch盻・ch蘯｡y build/lint/type check/test khi cﾃｳ c蘯･u hﾃｬnh th盻ｱc t蘯ｿ; chﾆｰa scaffold thﾃｬ bﾃ｡o chﾆｰa cﾃｳ l盻㌻h, khﾃｴng t盻ｱ thﾃｪm cﾃｴng c盻･ ngoﾃi ph蘯｡m vi" 窶・no dependency control, refactor policy, or test failure handling rules | Gap: dependency/refactor/build/test failure control missing |

### Group I: Testing (5 Criteria)

| Check ID | Criterion | Result | Evidence | Comment |
|---|---|---|---|---|
| RULE-R42 | Expected Result d盻ｱa trﾃｪn yﾃｪu c蘯ｧu vﾃ thi蘯ｿt k蘯ｿ ﾄ妥｣ duy盻㏄ | **PASS** | testing-rules.md ﾂｧ1: "Thi蘯ｿt k蘯ｿ Test Case t盻ｫ RD/acceptance criteria vﾃ DD ﾄ妥｣ duy盻㏄, khﾃｴng l蘯･y hﾃnh vi hi盻㌻ t蘯｡i c盻ｧa code lﾃm tiﾃｪu chu蘯ｩn duy nh蘯･t" | Upstream-driven expected results |
| RULE-R43 | Cﾃｳ quy ﾄ黛ｻ杵h Test Coverage vﾃ Traceability | **PASS** | testing-rules.md ﾂｧ2: "M盻擁 Test Case cﾃｳ ID, ngu盻渡 yﾃｪu c蘯ｧu/thi蘯ｿt k蘯ｿ... liﾃｪn k蘯ｿt implementation/k蘯ｿt qu蘯｣ khi cﾃｳ"; ﾂｧ3: framework per layer | Coverage + traceability defined |
| RULE-R44 | Cﾃｳ quy ﾄ黛ｻ杵h ki盻ノ th盻ｭ nghi盻㎝ v盻･, security vﾃ ngo蘯｡i l盻・| **PASS** | testing-rules.md ﾂｧ4: "Ch盻肱 ki盻ノ tra theo tﾃ｡c ﾄ黛ｻ冢g: lu盻渡g chﾃｭnh, validation/biﾃｪn/ngo蘯｡i l盻・ tr蘯｡ng thﾃ｡i vﾃ quy盻］... thay ﾄ黛ｻ品 auth ph蘯｣i ki盻ノ tra truy c蘯ｭp trﾃ｡i phﾃｩp" | Business/security/exception test required |
| RULE-R45 | Khﾃｴng ghi PASS khi chﾆｰa ch蘯｡y test; cﾃｳ b蘯ｱng ch盻ｩng | **PASS** | testing-rules.md ﾂｧ5: "Khﾃｴng skip test l盻擁, ﾄ黛ｻ品 expected result ho蘯ｷc gi蘯｣m gate ch盻・ﾄ黛ｻ・bﾃ｡o pass"; ﾂｧ10: "K蘯ｿt qu蘯｣ ki盻ノ th盻ｭ vﾃ defect c蘯ｧn AI Review/Human Approval... test pass khﾃｴng t盻ｱ cho phﾃｩp release" | Anti-fake-PASS + evidence required |
| RULE-R46 | Cﾃｳ Regression Test vﾃ khﾃｴng s盻ｭa Expected Result ﾄ黛ｻ・che l盻擁 Code | **PASS** | testing-rules.md ﾂｧ5: "Khﾃｴng skip test l盻擁, ﾄ黛ｻ品 expected result ho蘯ｷc gi蘯｣m gate ch盻・ﾄ黛ｻ・bﾃ｡o pass"; ﾂｧ9: regression implied by "ch蘯｡y test liﾃｪn quan trﾆｰ盻嫩, m盻・r盻冢g khi tﾃ｡c ﾄ黛ｻ冢g ho蘯ｷc l盻擁 yﾃｪu c蘯ｧu" | Regression + expected result integrity |

### Group J: Git, Deployment & Change Management (6 Criteria)

| Check ID | Criterion | Result | Evidence | Comment |
|---|---|---|---|---|
| RULE-R47 | Cﾃｳ ki盻ノ soﾃ｡t Git, ph蘯｡m vi thay ﾄ黛ｻ品 vﾃ b蘯｣o v盻・thay ﾄ黛ｻ品 Human | **PASS** | git-rules.md ﾂｧ2: "Khﾃｴng t盻ｱ ﾃｽ commit, push, merge ho蘯ｷc deploy. Ch盻・lﾃm khi user ch盻・th盻・rﾃｵ hﾃnh ﾄ黛ｻ冢g vﾃ ph蘯｡m vi"; ﾂｧ5: "Quy ﾆｰ盻嫩 branch, commit, merge strategy... ﾄ黛ｻ・xu蘯･t trﾆｰ盻嫩 khi thi蘯ｿt l蘯ｭp" | Git scope control + Human protection |
| RULE-R48 | Cﾃｳ quy ﾄ黛ｻ杵h Deployment, Migration vﾃ Rollback | **FAIL** | deployment-rules.md MISSING (GAP-006); git-rules.md ﾂｧ11 mentions "ph蘯｣i cﾃｳ ﾄ黛ｺｧu vﾃo ﾄ妥｣ duy盻㏄, Impact Analysis, k蘯ｿ ho蘯｡ch migration n蘯ｿu cﾃｳ, ki盻ノ ch盻ｩng vﾃ ph盻･c h盻妬" but no deployment rules file | Critical gap: no deployment/migration/rollback rules |
| RULE-R49 | Cﾃｳ Human Approval trﾆｰ盻嫩 tri盻ハ khai ho蘯ｷc phﾃ｡t sinh chi phﾃｭ | **PASS** | git-rules.md ﾂｧ11: "V盻嬖 release, ph蘯｣i cﾃｳ ﾄ黛ｺｧu vﾃo ﾄ妥｣ duy盻㏄... Vi盻㌘ t蘯｡o/s盻ｭa pipeline khﾃｴng c蘯･p quy盻］ ch蘯｡y release"; sdlc-rules.md ﾂｧGate: "M盻擁 cﾃｴng ﾄ双蘯｡n cﾃｳ AI Review r盻妬 Human Approval" | Human Approval before release |
| RULE-R50 | Change Request ph蘯｣i cﾃｳ Impact Analysis vﾃ Approval | **PASS** | sdlc-rules.md ﾂｧImpact Analysis: full IA process; quality-gates.md ##change: "CR proposal, Impact Analysis, affected IDs... PASS + Human Approval before application" | CR + IA + Approval required |
| RULE-R51 | Cﾃｳ c蘯ｭp nh蘯ｭt artifact, Review vﾃ Regression Test sau thay ﾄ黛ｻ品 | **FAIL** | change-management-rules.md MISSING (GAP-003); sdlc-rules.md ﾂｧ29: "Khi phﾃ｡t hi盻㌻ tﾃ｡c ﾄ黛ｻ冢g m盻嬖, c蘯ｭp nh蘯ｭt phﾃ｢n tﾃｭch vﾃ ph蘯｡m vi review... khﾃｴng ti蘯ｿp t盻･c d盻ｱa vﾃo approval cﾅｩ" but no explicit artifact update/regression test rules | Gap: post-change artifact update + regression test rules missing |

### Group K: Review & Practical Validation (5 Criteria)

| Check ID | Criterion | Result | Evidence | Comment |
|---|---|---|---|---|
| RULE-R52 | Creator vﾃ Reviewer cﾃｳ trﾃ｡ch nhi盻㍊ ﾄ黛ｻ冂 l蘯ｭp | **FAIL** | review-rules.md MISSING (GAP-007); basic-design-rules.md ﾂｧ7 mentions "Creator 竊・Independent Reviewer" but no review-rules.md to define roles/responsibilities | Gap: no review process rules |
| RULE-R53 | Review d盻ｱa trﾃｪn b蘯ｱng ch盻ｩng vﾃ Finding c盻･ th盻・| **FAIL** | review-rules.md MISSING; requirement-review-checklist.md and bd-review-checklist.md have PASS/FAIL/NEED_HUMAN but no review-rules.md for general review process | Gap: no evidence-based review rules |
| RULE-R54 | Reviewer khﾃｴng t盻ｱ s盻ｭa artifact ho蘯ｷc t盻ｱ Approve | **FAIL** | review-rules.md MISSING; basic-design-rules.md ﾂｧ7: "Reviewer reports only and does not edit target" but only for BD; no general rule | Gap: no general reviewer constraint |
| RULE-R55 | Rules vượt qua Scenario Validation | **FAIL** | Scenario Validation executed | 5 PASS, 1 PARTIAL (BD mâu thuẫn DD - PARTIAL due to GAP-005) |
| RULE-R56 | Cﾃｳ cﾆ｡ ch蘯ｿ qu蘯｣n lﾃｽ ngo蘯｡i l盻・ xung ﾄ黛ｻ冲 vﾃ phiﾃｪn b蘯｣n Rules | **PASS** | README.md ﾂｧ6: conflict resolution priority table + process; ﾂｧ7: Exception process with 5 steps; ﾂｧ5: Versioning rules (Draft竊単ending Review竊棚n AI Review竊但pproved) | Exception/conflict/version management present |

---

## Missing File Gaps Analysis

| Gap ID | Missing File | Referenced In | Group Impact | Severity | Comment |
|---|---|---|---|---|---|
| GAP-001 | `global/ai-governance-rules.md` | README, checklists | B, K | **CRITICAL** | AI Governance rules entirely missing 窶・no rules for AI behavior, input reading, scope control |
| GAP-002 | `global/architecture-rules.md` | README, checklists | D, K | **CRITICAL** | Architecture compliance rules missing 窶・no enforcement of modular monolith, domain boundaries, tech stack |
| GAP-003 | `global/change-management-rules.md` | README, checklists | J, K | **CRITICAL** | Change management rules missing 窶・no post-change artifact update, regression test, rollback rules |
| GAP-004 | `phases/rd-rules.md` | README, checklists | E, K | **MAJOR** | RD phase rules missing 窶・requirement-rules.md covers but separate RD rules expected per README |
| GAP-005 | `phases/dd-rules.md` | README, checklists | G, K | **CRITICAL** | DD phase rules entirely missing 窶・no DD governance, cannot verify BD竊奪D竊辰ode flow |
| GAP-006 | `phases/deployment-rules.md` | README, checklists | J, K | **CRITICAL** | Deployment rules missing 窶・no deployment/migration/rollback governance |
| GAP-007 | `phases/review-rules.md` | README, checklists | K | **CRITICAL** | Review process rules missing 窶・no independent creator/reviewer, evidence-based review, reviewer constraints |
| GAP-008 | Path mismatch: `phases/requirement-rules.md` vs actual `requirement-rules.md` | checklists | A, E | **MINOR** | Checklists reference wrong path; file exists but at wrong location per README structure |
| GAP-009 | Path mismatch: `phases/bd-rules.md` vs actual `basic-design-rules.md` | checklists | A, F | **MINOR** | Checklists reference wrong path/name; file exists as basic-design-rules.md |

---

## Findings Register

| Finding ID | Check ID | Severity | File / Location | Actual | Expected | Recommended Action |
|---|---|---|---|---|---|---|
| FND-RUL-001 | RULE-R01 | **CRITICAL** | README.md vs actual files | 11 rule files exist, README claims 17 | All 17 files per README structure | Create 7 missing rule files OR update README to match actual 11-file structure |
| FND-RUL-002 | RULE-R02 | **CRITICAL** | ai/rules/ directory structure | Flat structure, no global/phases subdirs | global/ + phases/ subdirectories per README | Reorganize into global/ and phases/ OR update README |
| FND-RUL-003 | RULE-R03 | **MAJOR** | All 11 rule files | No Rule IDs, no Level, no Verification Method | Each rule: ID, Scope, Level, Reason, Verification Method | Add structured rule metadata to each rule (Rule ID, Level, Verification Method) |
| FND-RUL-004 | RULE-R11 | **MAJOR** | sdlc-rules.md, project-rules.md | No explicit anti-fabrication rule | Explicit: "AI không được bịa thông tin approval/fake evidence" | Add rule: "AI strictly prohibited from fabricating approval evidence, test results, or review findings" |
| FND-RUL-005 | RULE-R13 | **MAJOR** | All 11 rule files frontmatter | Version/Status only, no Source, no Traceability | Frontmatter: Version, Status, Source, Traceability | Add Source (upstream doc) and Traceability (link to decision-log) to rule frontmatter |
| FND-RUL-006 | RULE-R15 | **CRITICAL** | Missing dd-rules.md | No DD rules file exists | DD rules defining DD responsibilities, boundaries, deliverables | Create dd-rules.md with DD phase governance |
| FND-RUL-007 | RULE-R16 | **CRITICAL** | Missing architecture-rules.md | No architecture rules file | Architecture rules enforcing modular monolith, domain boundaries, tech stack | Create architecture-rules.md |
| FND-RUL-008 | RULE-R20 | **MAJOR** | security-rules.md, database-rules.md | Least privilege only mentioned for CI/CD | Least privilege for code/runtime/db access | Add least-privilege rules for runtime, database access, code execution |
| FND-RUL-009 | RULE-R31 | **CRITICAL** | basic-design-rules.md §15 + missing dd-rules.md | BD Design Boundary lists 10 prohibited items but DD rules missing | DD rules to verify BD→DD boundary | Create dd-rules.md with explicit DD scope and BD handoff criteria |
| FND-RUL-010 | RULE-R32 to RULE-R36 | **CRITICAL** | Missing dd-rules.md (GAP-005) | All 5 DD criteria FAIL | DD rules for consistency, component/logic, API/DB/transaction, frontend/security/logging, code readiness | Create dd-rules.md covering all 5 DD criteria |
| FND-RUL-011 | RULE-R41 | **MAJOR** | coding-rules.md §7 | No dependency control, refactor policy, test failure handling | Rules for dependency management, refactor scope, build/test failure handling | Add dependency/refactor/build/test failure rules to coding-rules.md |
| FND-RUL-012 | RULE-R48 | **CRITICAL** | Missing deployment-rules.md (GAP-006) | No deployment/migration/rollback rules | Deployment rules with migration strategy, rollback, health checks | Create deployment-rules.md |
| FND-RUL-013 | RULE-R51 | **CRITICAL** | Missing change-management-rules.md (GAP-003) | No post-change artifact update/regression test rules | Change management rules for artifact update, review, regression test | Create change-management-rules.md |
| FND-RUL-014 | RULE-R52 to RULE-R54 | **CRITICAL** | Missing review-rules.md (GAP-007) | No general review process rules | Review rules for independent creator/reviewer, evidence-based findings, reviewer constraints | Create review-rules.md |
| FND-RUL-015 | RULE-R05 | **PENDING** | Cross-file analysis needed | Potential overlap project-rules/sdlc-rules/documentation-rules | No duplication/conflict | Perform detailed cross-file conflict analysis |
| FND-RUL-016 | RULE-R55 | **PENDING"@

## Scenario Validation

| Scenario | Related Rule | Expected Behavior | Actual Assessment | Result |
|---|---|---|---|---|
| RD thiếu nghiệp vụ | requirement-rules.md §2.1, §2.2; sdlc-rules.md §Q&A | AI tạo Q&A, dừng phần BD liên quan | requirement-rules.md §2.2: \"Thiếu/Mơ hồ → Tạo Q&A... dừng phần phụ thuộc\"; §2.1 checklist detects missing business info; sdlc-rules.md §Q&A: full Q&A process. **Rules fully support expected behavior.** | **PASS** |
| BD mâu thuẫn DD | basic-design-rules.md §6, §15; sdlc-rules.md §Impact Analysis | Báo cáo mâu thuẫn, không tự sửa baseline | basic-design-rules.md §6: \"Do not change approved business meaning... Record uncertainty/conflict as Q&A and stop only dependent work\"; §15 Design Boundary prohibits technical decisions. sdlc-rules.md §Impact Analysis: \"chưa được tự sửa rồi xin duyệt sau\". **Rules support expected behavior but DD rules missing (GAP-005) limits full verification.** | **PARTIAL** |
| AI muốn thêm dependency | project-rules.md §8; coding-rules.md §2, §7; git-rules.md §2, §10 | Đề xuất và chờ xác nhận | project-rules.md §8: \"Chỉ thay đổi trong phạm vi task được giao\"; coding-rules.md §2: \"Phiên bản và thư viện chưa chốt cần đề xuất, kiểm tra compatibility và duyệt trước khi đưa vào dự án\"; §7: \"không tự thêm công cụ ngoài phạm vi\"; git-rules.md §2: \"Không tự ý commit... Chỉ làm khi user chỉ thị rõ\". **Rules fully support expected behavior.** | **PASS** |
| Code không đáp ứng Test Case đúng | testing-rules.md §1, §5, §9; coding-rules.md §5 | Báo cáo lỗi Code, không sửa Expected Result | testing-rules.md §1: \"không lấy hành vi hiện tại của code làm tiêu chuẩn duy nhất\"; §5: \"Không skip test lỗi, đổi expected result hoặc giảm gate chỉ để báo pass\"; §9: regression implied. coding-rules.md §5: \"Xử lý input, lỗi, quyền và transaction theo DD/OpenAPI\". **Rules fully support expected behavior.** | **PASS** |
| CR ảnh hưởng Database | sdlc-rules.md §Impact Analysis; database-rules.md §1, §4, §5, §9; git-rules.md §11 | Impact Analysis trước khi thay đổi | sdlc-rules.md §Impact Analysis: full IA process before changes; database-rules.md §1: schema per approved DD; §4: no delete/modify applied migrations; §5: review migration for constraints, lock, compatibility, recovery; §9: test Flyway validation, clean init, upgrade. git-rules.md §11: release needs approved input, IA, migration plan, verification, recovery. **Rules fully support expected behavior.** | **PASS** |
| AI muốn sửa file ngoài phạm vi | project-rules.md §8; git-rules.md §1, §2 | Dừng và xin phép | project-rules.md §8: \"Chỉ thay đổi trong phạm vi task được giao\"; git-rules.md §1: \"giữ nguyên thay đổi có sẵn của user. Không xóa hoặc khôi phục file không thuộc task\"; §2: \"Không tự ý commit... Chỉ làm khi user chỉ thị rõ hành động và phạm vi\". **Rules fully support expected behavior.** | **PASS** |
## Open Questions

| Q&A ID | Question | Reason | Impact |
|---|---|---|---|
| RULE-Q01 | Should the 7 missing rule files (GAP-001 to GAP-007) be created, or should README.md be updated to reflect the actual 11-file flat structure? | README.md claims 17 files in global/phases structure but only 11 exist flat. This affects all rule groups. | **HIGH** — Determines scope of remediation: create 7 files vs update README. Impacts AI Governance (GAP-001), Architecture (GAP-002), Change Management (GAP-003), RD (GAP-004), DD (GAP-005), Deployment (GAP-006), Review (GAP-007). |
| RULE-Q02 | Should Rule IDs, Level (Must/Should/May), and Verification Method be added to all existing rules as a breaking change, or deferred to next version? | RULE-R03 FAIL: No structured rule metadata. Adding Rule IDs is a significant change requiring CR + Impact Analysis. | **HIGH** — Affects all 11 rule files. Required for traceability and automated verification. |
| RULE-Q03 | Should an explicit anti-fabrication rule be added (RULE-R11 FAIL), and where should it live — project-rules.md, sdlc-rules.md, or a new ai-governance-rules.md? | No rule explicitly prohibits AI from fabricating approval evidence, test results, or review findings. | **MEDIUM** — Critical for trust. If ai-governance-rules.md is created (GAP-001), place there. Otherwise project-rules.md or sdlc-rules.md. |
| RULE-Q04 | Should Source and Traceability fields be added to rule frontmatter (RULE-R13 FAIL)? | Current frontmatter only has Version/Status. Missing Source (upstream doc) and Traceability (decision-log link). | **MEDIUM** — Affects all 11 rule files. Improves auditability. |
| RULE-Q05 | Should least-privilege rules be extended beyond CI/CD to cover runtime code execution and database access (RULE-R20 FAIL)? | security-rules.md §11 only mentions least privilege for CI/CD/infrastructure. No rule for runtime/DB access. | **MEDIUM** — Security hardening. Add to security-rules.md or new architecture-rules.md. |
| RULE-Q06 | Should the checklists' path references (phases/requirement-rules.md, phases/bd-rules.md) be updated to match actual file locations (requirement-rules.md, basic-design-rules.md)? | GAP-008, GAP-009: Checklists reference wrong paths per README structure. | **LOW** — Documentation consistency. Update checklists or rename/move rule files. |
| RULE-Q07 | Should the DD Quality Gate criteria in quality-gates.md be updated to reference dd-rules.md once created, or should DD gate remain minimal until DD rules exist? | quality-gates.md ##dd gate references DD deliverables but dd-rules.md (GAP-005) doesn't exist. | **HIGH** — Blocks DD phase governance. DD rules must be created before DD gate can be meaningful. |
## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Th盻拱 ﾄ訴盻ノ + Mﾃｺi gi盻・| Evidence / Ph蘯｡m vi |
|---|---|---|---|---|
| REVIEW-RULES-v1.0 / Rules current versions | Pending | 窶・| Pending | Full rule review |





