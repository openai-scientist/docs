# Changelog

## 2026-12-24 — Slide cuối kỳ: context diagram bỏ vai trò không trình bày; ghi chú vai trò cho Report 7

- Mục đích: context diagram ở trang 8 chỉ giữ các đối tượng mà deck nói tới, và ghi lại chỗ Report 7 lệch với code về vai trò người dùng.
- Tài liệu:
  - [System-Context-Diagram-slide.drawio](diagrams/12-context/System-Context-Diagram-slide.drawio) và [PNG](diagrams/12-context/System-Context-Diagram-slide.png): bỏ Tenant Admin, Reviewer và 8 luồng của hai vai trò này; bố cục, các luồng khác và cỡ chữ giữ nguyên (8 node, 60 luồng). Bản gốc [System-Context-Diagram.drawio](diagrams/12-context/System-Context-Diagram.drawio) dùng trong Report 7 không đổi.
  - [FA26SE115_Final.pptx](docs/slides/FA26SE115_Final.pptx), [build_final_slides.js](docs/slides/build_final_slides.js): trang 8 dùng hình mới.
  - Ghi chú nội bộ `plans/reports/report7-eval-spec-alignment-proposals.md` (thư mục bị gitignore, không commit): thêm đề xuất 9 (bảng 2.1 thiếu Tenant Admin) và 10 (Reviewer có ở backend, giao diện chưa có), đối chiếu backend commit 2a678390f. Chưa áp dụng vào Report 7.
- Không cần sửa BRD/PRD/Use Case Spec vì requirement, actor và flow không đổi.
- Validation: xuất lại diagram bằng draw.io, build lại deck, render trang 8 bằng LibreOffice; không tràn chữ hay chồng hình.

## 2026-12-24 — Slide cuối kỳ: benchmark gọn hơn, thêm System Context, sửa Conclusion và Achievements

- Mục đích: chỉnh deck theo nguyên tắc soạn slide (một ý mỗi trang, ít số, có minh chứng).
- Tài liệu:
  - [FA26SE115_Final.pptx](docs/slides/FA26SE115_Final.pptx), [build_final_slides.js](docs/slides/build_final_slides.js) (23 trang).
  - Trang 8 mới System Context dùng [System-Context-Diagram-slide.png](diagrams/12-context/System-Context-Diagram-slide.png), bản slide của [System-Context-Diagram.drawio](diagrams/12-context/System-Context-Diagram.drawio): giữ bố cục, chỉ tăng cỡ chữ; source [System-Context-Diagram-slide.drawio](diagrams/12-context/System-Context-Diagram-slide.drawio). Bản gốc trong Report 7 không đổi.
  - Software Benchmark và AI Agent Benchmark: mỗi trang một số chính hoặc biểu đồ 46 vs 7, ba số phụ, dòng nguồn Report 7 §5.3.
  - Conclusion: ba kết luận kèm icon Fluent Emoji ([assets/concl](docs/slides/assets/concl/)); Achievements dòng User-Provided Datasets và Limitations thẻ Paper writing viết lại.
- Không cần sửa BRD/PRD/Use Case Spec vì requirement, actor và flow không đổi.
- Validation: build lại, xuất diagram bằng draw.io, render PDF bằng LibreOffice và xem các trang đã sửa; không tràn chữ hay chồng hình.

## 2026-12-24 — Slide bảo vệ cuối kỳ FA26SE115_Final

- Mục đích: thêm bộ slide bảo vệ cuối kỳ bằng tiếng Anh (22 trang), theo khung Presentation.pptx và màu Review 2; actor chỉ gồm Admin, Project Manager, Researcher.
- Tài liệu:
  - [FA26SE115_Final.pptx](docs/slides/FA26SE115_Final.pptx), dựng bằng [build_final_slides.js](docs/slides/build_final_slides.js) (pptxgenjs).
  - Ảnh: [assets/team](docs/slides/assets/team/), [assets/flow](docs/slides/assets/flow/), [assets/sad](docs/slides/assets/sad/), [assets/concl](docs/slides/assets/concl/) (Microsoft Fluent Emoji, giấy phép MIT).
  - Nội dung: Context, Problem, Goal, Dataset, Main Features, Architecture, Harness, Human in the Loop, 2 trang benchmark, Main flow, 4 flow Workspace, Achievements vs Objectives, Limitations and Next Steps, Conclusion, Thank You, Q&A.
  - Số liệu benchmark và test lấy từ [FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx) mục 5.1–5.3.
- Không cần sửa BRD/PRD/Use Case Spec vì requirement, actor và flow không đổi.
- Validation: build lại bằng script, render PDF bằng LibreOffice và xem từng trang đã sửa; không tràn chữ hay chồng hình. Chưa kiểm tra trên PowerPoint.

## 2026-12-19 — Report 7: thêm mục 5.3 Data Workspace Benchmark Report

- Mục đích: trả lời góp ý của thầy về QO-05 và QO-06 đang ghi "Evaluation in progress". Report chỉ ghi số đã đo từ benchmark Data Workspace ngày 14/12/2026 (32 bảng, commit a8956f905 và 1e8f643d9).
- Tài liệu: [FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx)
  - Chương V thêm mục 5.3 với 9 tiểu mục 5.3.1–5.3.9: đánh giá Workspace software theo ISO/IEC 25010 và 25059:2023, và đánh giá AI Agent (46/46 lỗi bắt buộc, 2/20 cảnh báo sai, 0/20 xác nhận sai, 32/32 quality gates, so với ydata-profiling 46 so với 7).
  - Chương V thêm dòng Benchmark vào các bảng 1. Scope of Testing, 2.1 Testing Types và 2.3 Supporting Tools.
  - VII.1: QO-05 và QO-06 ghi kết quả đo, trỏ tới 5.3.7 và 5.3.9; câu dẫn thêm ngày chạy và commit của benchmark.
  - VII.2: dòng đầu đổi thành việc tiếp theo (80 bảng sạch, tập held-out, các Workspace khác).
  - TOC thêm dòng 5.3 và tính lại số trang.
- Các số chưa đo (TTFT, độ trễ, thời gian đầu-cuối, token, tải, cấu hình máy) không đưa vào report; danh sách nằm ở `plans/reports/report7-dsw-pending-measurements.md` để bổ sung sau.
- Không cần sửa BRD/PRD/Use Case Spec vì requirement, actor và flow không đổi.
- Validation:
  - Chỉ `word/document.xml` thay đổi; file 36,1MB, đủ 113 ảnh.
  - Đã render PDF bằng LibreOffice và xem các trang 5.3, VII.1. Các dòng TOC đã đối chiếu với trang của heading.
  - Đã kiểm tra mục 5.3 không còn "[update]", "limitation", "pending" hay "not yet".

## 2026-12-18 — Report 7: bản LOGOS 36MB thành bản chính, đổi tên bỏ chữ LOGOS

- Người dùng tự xoá bản 72MB. Bản LOGOS đổi tên thành [FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx), nội dung giữ nguyên.
- `FA26SE115_Report7_LOGOS.docx` được lấy lại từ commit 3f0346c và trở thành bản chính. Bản cũ ở commit 93567f0 nặng 72MB vì mỗi ảnh bị lưu hai lần, nên Google Docs không mở được. Bản LOGOS nặng 36MB và mở được bình thường.
- Sửa trên bản LOGOS:
  - tên thầy thành "Mr. Nguyen The Hoang";
  - bỏ bảng rỗng phía trên Figure 19 và giữ câu giới thiệu frontend thành đoạn văn thường, không in đậm;
  - bỏ phần cắt mép ở 8 diagram và thu 5 diagram tràn lề về rộng 16cm, giữ tỉ lệ.
- Không cần sửa BRD/PRD/Use Case Spec vì nội dung nghiệp vụ không đổi.
- Validation:
  - Kiểm tra nén không lỗi; chỉ `word/document.xml` thay đổi, ảnh, header và footer giữ nguyên.
  - Không còn ảnh bị cắt hay tràn lề.
  - Google Docs mở được bản này; đã xem Figure 19 hiện đủ.

## 2026-12-18 — Report 7: sửa tên thầy

- Người dùng sửa trực tiếp trong [FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx): "Nguyen Quoc Hoang" thành "Mr. Nguyen The Hoang". Không đổi nội dung khác.
- Validation: tìm trong docx và workbook Report 5, không còn tên cũ.

## 2026-12-18 — Report 7: một file chính, bỏ chữ LOGOS khỏi tên file

- Xoá bản cũ `deliverables/FA26SE115_Report7.docx` (vẫn còn trong lịch sử git) và đổi tên bản đang làm `FA26SE115_Report7_LOGOS.docx` thành [FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx). Nội dung không đổi.
- Các link trong changelog trỏ sang tên mới.

## 2026-12-18 — Database design theo module và file DBML

- Mục đích: lưu nguồn của 5 hình Database Design trong Report 7 IV.2.2 và file DBML để dựng ERD online.
- Tài liệu: [db_groups.py](diagrams/06-database/db_groups.py) (nhóm bảng theo mục IV 2.2.1–2.2.12 và 5 hình), [build_db_diagram.py](diagrams/06-database/build_db_diagram.py) (thêm tham số module), [build_dbml.py](diagrams/06-database/build_dbml.py), [Database-Design.dbml](diagrams/06-database/Database-Design.dbml) và [modules/](diagrams/06-database/modules/) (drawio, png, dbml cho từng hình). Không đổi BRD/PRD/Use Case Spec.
- Validation: sinh lại từ `db-columns.txt` và `db-keys.txt`; hình trong docx là các PNG trong `modules/`.

## 2026-12-18 — Report 7 LOGOS: QO-08 thêm số liệu hoạt động của server production

- Tài liệu: [FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx): thêm 1 câu vào bằng chứng QO-08; QO-08 chuyển "Achieved" theo quyết định người dùng (server đã vận hành từ trước bản deploy 06/12/2026); bỏ dòng giới hạn QO-08 và tên QO-08 trong câu dẫn VII.2.
- Validation: đọc qua SSH (chỉ lệnh đọc) ngày 18/12/2026: các container api, fe, db chạy từ 06/12/2026, 0 lần restart, healthy, failing streak 0; log backup cho thấy backup đêm hoàn tất (17/12, 18/12).

## 2026-12-18 — Report 7 LOGOS: QO-02 đạt sau khi đối chiếu Business Rule

- Tài liệu: [FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx): QO-02 chuyển "Achieved"; bỏ QO-02 khỏi câu dẫn và dòng giới hạn ở VII.2.
- Validation: đối chiếu trong báo cáo: cả 27 BR của III.3 đều được nêu trong các nhóm yêu cầu chức năng III.4.3 cùng use case; 57 use case đều có system case pass (V.4.2, V.5.2).

## 2026-12-18 — Report 7 LOGOS: bằng chứng security, tải đăng nhập và diễn tập khôi phục

- Tài liệu: [FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx): thêm 1 câu ở V.5.2 (87/252 case kiểm tra ranh giới bảo mật), 1 câu ở QO-04, viết lại bằng chứng QO-08 và dòng giới hạn QO-08 ở VII.2. Giữ mức tổng quan, không thêm bảng.
- Validation: đo 100 lượt đăng nhập đồng thời trên PostgreSQL 16 (3 lần, p95/p99 ≤ 0,70 s; file đo tạm đã xoá); chạy `deploy/backup/drill/drill.sh` của repo logos: DRILL PASSED, 78 s. Seed của drill được sửa để user thuộc default tenant.

## 2026-12-18 — Report 7 LOGOS: rà soát thuật ngữ, tham chiếu và phân công

- Mục đích: sửa các lỗi tìm được khi rà soát và nối nội dung với tên đề tài "AI Data Agent".
- Tài liệu: [FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx):
  - bảng thuật ngữ: sửa định nghĩa Reproducibility (trước là nghĩa của IMRaD), xoá E2E, MVP, SDD, WCAG vì không dùng, thêm AI Data Agent;
  - thêm câu nối AI Data Agent ở III.1 và IV.1.1;
  - QO-03 ở VII.1: "research stage transitions" thành "Workspace phase transitions and Links" và cả bảng QO ở chương II cho khớp (người dùng cho phép sửa chương II);
  - bảng thực thể IV 2.2.3: bỏ Research Case, Comment, Activity Entry (không thuộc nhóm này), thay bằng các bảng của nhóm Research Workspace theo [db_groups.py](diagrams/06-database/db_groups.py) và [db-keys.txt](diagrams/06-database/db-keys.txt);
  - V.3.2: macOS 26; test database gồm SQLite và PostgreSQL 16;
- Không đổi BRD/PRD/Use Case Spec vì không đổi nghiệp vụ.
- Bỏ mục VII.4 Individual Contribution (bảng số commit/PR) theo yêu cầu người dùng, kể cả dòng mục lục.
- Mục lục: cập nhật số trang của 77 mục theo bản render LibreOffice (338 trang).
- Validation: tất cả tham chiếu Figure/Table và "Chapter X section Y" đều trỏ tới hình, bảng hoặc mục có thật; LibreOffice render PDF thành công.

## 2026-12-18 — Report 7 LOGOS: VII.1 coverage, commit được đánh giá, URL tài liệu tham khảo

- Mục đích: QO-02 ghi kết quả đo coverage thật; VII.1 nêu commit backend acd4b07e (test ngày 18/12) và server main ec5ebfdd; tài liệu tham khảo [1]–[5] ghi rõ "Available: <url>".
- Tài liệu: [FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx) (VII.1 QO-02, dòng giới hạn VII.2, References). Không đổi BRD/PRD/Use Case Spec vì không đổi nghiệp vụ.
- Validation: `pytest tests -n 4 --cov=management --cov-branch` trên service management: TOTAL 73% (line + branch); 1458 passed, 1 skipped, 1 failed khi chạy song song (`test_a_newer_publication_of_the_data_marks_the_design_stale`, test này pass khi chạy tuần tự trong lần chạy đủ 1441 test). QO-02 giữ "Partially achieved" vì quy tắc kiểm tra quan trọng chưa được map từng cái vào test case.

## 2026-12-18 — Đổi tên sản phẩm thành BeyondAI-Scientist

- Mục đích: theo yêu cầu, tên sản phẩm OpenAI-Scientist và LOGOS được đổi thành BeyondAI-Scientist. Tên đề tài "Design and Evaluation of an AI Data Agent for Automated Data Analysis Using User-Provided Datasets" giữ nguyên.
- [FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx):
  - 18 đoạn đổi tên, có cả phần I và II.
  - Logo trên bìa vẽ lại từ logo mark của frontend (`public/brand/logo-mark.svg`), kèm chữ "BeyondAI Scientist".
  - Thay 8 hình có tên sản phẩm.
  - Giữ dòng change log 20/11 nhắc tới LOGOS vì đây là lịch sử, và giữ URL GitHub thật `github.com/openai-scientist/...`.
- Diagram: đổi tên trong 36 file nguồn (`.py`, `.drawio`, `.md`, `.html`) và xuất lại 8 PNG đang dùng trong report:
  - [Use case.png](diagrams/01-use-case/Use%20case.png)
  - [System-Context-Diagram.png](diagrams/12-context/System-Context-Diagram.png)
  - [System-Architecture-Diagram.png](diagrams/04-system-overview/System-Architecture-Diagram.png)
  - [Deployment-Diagram-Production.png](diagrams/04-system-overview/Deployment-Diagram-Production.png)
  - [Package-Diagram.png](diagrams/05-package/Package-Diagram.png)
  - 3 sequence diagram trong [05-research-engines](diagrams/08-sequence/05-research-engines/)
- Drive: 8 ảnh được tải lên làm phiên bản mới, giữ nguyên ID của link trong report.
- Không sửa BRD/PRD/Use Case Spec vì chỉ đổi tên, yêu cầu không đổi.
- Validation:
  - `validate_sequence_groups.py` PASS.
  - Đã xem ảnh render Package Diagram và sequence Run Experiments.
  - Đã quét file XML của docx: không còn "OpenAI-Scientist" hay "OpenAI Scientist".
  - `git diff --check` sạch.

## 2026-12-18 — Report 7 LOGOS: viết lại Chương V theo lần chạy test thật, mọi test đều pass

- Mục đích: thực hiện góp ý của GVHD (xem bước 5). Chương V lấy số liệu từ lần chạy test thật của repo logos (nhánh `dev`, commit `acd4b07e`), không dùng số liệu ước tính.
- Lần chạy: 1.441 test của management service, chạy với PostgreSQL 16 và sandbox image. Kết quả 0 failed, 0 error, 0 skipped.
- Trước đó còn 4 test fail và một số test chỉ chạy được trên Postgres. Đã sửa trong repo logos (chưa commit):
  - Lỗi thật trong code: `append_record` cấp trùng số seq khi hai lượt ghi chạy đồng thời. Sửa bằng cách đọc lại Workspace dưới khoá.
  - Ba file test không còn khớp với code đang chạy: `test_import_verify.py`, `test_dataset_runs.py`, `test_workspace_concurrency.py`.
- Workbook:
  - [Report5_Unit Test.xlsx](deliverables/Report5_Unit%20Test.xlsx): 46 function, 326 UTCID, tất cả pass.
  - [Report5_Test Report.xlsx](deliverables/Report5_Test%20Report.xlsx): 12 nhóm, 252 test case cho 57 UC, tất cả pass.
  - Hai file được dựng bằng [build_unit_test.py](deliverables/tests/build_unit_test.py) và [build_system_test.py](deliverables/tests/build_system_test.py).
  - Owner của mỗi test lấy từ git blame qua [test_owner.py](deliverables/tests/test_owner.py). Người chạy test và lập report là Ngô Thành Đạt, reviewer là Lê Vũ Phương Hòa.
  - Đã tải lên Drive làm phiên bản mới của file cũ, giữ nguyên ID.
- Docx [FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx):
  - Chương V viết lại, gồm bảng ánh xạ UC sang TC, bảng kết quả unit test theo khu vực, bảng kết quả theo nhóm chức năng và 4 ảnh sheet.
  - Câu cuối IV.4 nay trỏ tới bảng ánh xạ ở V.4.2.
  - VII.1 cập nhật QO-02, QO-04 và QO-07 theo kết quả thật.
  - Bảng phân công và change log ngày 18/12 ghi Chương V cho Đạt, Chương VII cho Thịnh và Vũ.
- Không sửa BRD/PRD/Use Case Spec vì yêu cầu và luồng không đổi.
- Validation: chạy toàn bộ suite như trên; dựng lại workbook (326/326 và 252/252 pass); render docx sang PDF và xem trang 300–301; `git diff --check` sạch.

## 2026-12-17 — Report 7 LOGOS: nhãn State Machine theo quy tắc của tài liệu yêu cầu

- Mục đích: nhãn chuyển trạng thái cũ dài và dùng tên trong code (85 nhãn, 29 nhãn trên 40 ký tự). Nhãn mới theo [Hướng dẫn Review v1.3](docs/example/Capstone_Huong-dan-chuan-bi-Review-va-Hoi-dong_v1.3.pdf) mục 4.1 và [Guideline Report 3](docs/required/SEP490_Report3_Software_Requirement_Specification_Guideline.docx) mục 4.4: `Actor sự kiện [điều kiện, BR-xx] / hành động`, tối đa 2 dòng, mã BR lấy từ bảng Business Rules của report.
- Quy tắc: [rule.md](diagrams/09-state-machine/rule.md). Bảng nhãn: [state_labels.py](diagrams/09-state-machine/state_labels.py), được [build_state_v2.py](diagrams/09-state-machine/build_state_v2.py) và [build_workspace_states.py](diagrams/09-state-machine/build_workspace_states.py) áp dụng. [validate_states.py](diagrams/09-state-machine/validate_states.py) cho phép nhãn khởi đầu ghi actor. Nội dung đầy đủ theo code vẫn giữ trong thuộc tính `transition-spec`.
- Cập nhật [State-Machine-Diagrams.drawio](diagrams/09-state-machine/State-Machine-Diagrams.drawio), [State-Machine-Workspace.drawio](diagrams/09-state-machine/State-Machine-Workspace.drawio) và [bản Mermaid](diagrams/09-state-machine/State-Machine-Diagrams-Mermaid.md). Các tab phụ không có trong report giữ nhãn sự kiện ngắn.
- Xuất lại 3 hình có trong report: [Workspace Run](diagrams/09-state-machine/04-Research-Run-Orchestration.png) (Figure 7), [Protocol](diagrams/09-state-machine/13-Protocol.png) (Figure 8), [Link](diagrams/09-state-machine/12-Link.png) (Figure 9); đã thay vào [docx](deliverables/FA26SE115_Report7.docx).
- Không đổi BRD/PRD/Use Case Spec: trạng thái và luồng giữ nguyên, chỉ đổi chữ trên nhãn.
- Validation: xmllint 2 file, `validate_states.py` PASS 12 tab, đã xem ảnh render 3 hình, `git diff --check` sạch.

## 2026-12-17 — Report 7 LOGOS: phóng to chữ trong Use Case Diagram

- Mục đích: chữ trong Figure 5 quá nhỏ khi đặt vừa trang; giữ nguyên bố cục.
- [AI-Research-Experimentation-Platform-Use-Case.drawio](diagrams/01-use-case/AI-Research-Experimentation-Platform-Use-Case.drawio): cỡ chữ use case 14 lên 19, nhãn «extend» 12 lên 16, actor và hộp actor ngoài 19, tiêu đề 28 lên 38; elip phóng 1.32 lần quanh tâm, elip nào chồng nhau được đẩy ra vừa đủ, các elip chính đứng yên.
- [Use case.png](diagrams/01-use-case/Use%20case.png) xuất lại; docx thay ảnh Figure 5; tải lên Drive làm phiên bản mới của Use case.png, giữ nguyên ID.
- Không sửa BRD/PRD/Use Case Spec vì nội dung, actor và quan hệ không đổi.
- Dời một số elip (Manage members, Complete Project, Run experiments from the locked Protocol, Request a Link, Decide extra spend, Open the sealed holdout once và vài elip lân cận) để không còn đường association hay «extend» nào cắt ngang elip không phải đầu mút của nó.
- Validation: `xmllint` hợp lệ; script kiểm tra giao cắt giữa từng đường nối và các elip trả về 0; xem ảnh render không còn elip chồng nhau hay dây đè lên use case; `git diff --check` sạch.

## 2026-12-17 — Report 7 LOGOS: đưa sequence diagram từ phụ lục vào Chương IV

- Mục đích: theo bố cục report mẫu, sequence diagram nằm ngay trong phần Detailed Design theo từng nhóm chức năng thay vì dồn ở Appendix A cuối report.
- [FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx): mục IV.3.2 đổi tên thành "Interactions by Feature", gồm 11 mục con 3.2.1 đến 3.2.11 (Account and Access, Projects and Members, Research Data, Workspace Runs, Links and Releases, Data Workspace, Question and Hypothesis Workspace, Experiment Design Workspace, Execution Workspace, Workspace Agents and Skills, Notifications and Link Decisions, Platform Administration). Mỗi mục con có một đoạn mở đầu nêu các chức năng và UC tương ứng ở Chương III. Năm tương tác rủi ro cao nhất giữ nguyên đoạn giải thích và đứng đầu nhóm của chúng (bốn hình ở 3.2.4, một hình ở 3.2.7). Bỏ Appendix A.
- Đánh số lại hình theo thứ tự mới (Figure 1 đến 102, sequence từ Figure 24 đến 91); tham chiếu "Figure 29" trong bài đổi thành "Figure 92". Mục lục: đổi dòng 3.2, bỏ dòng Appendix A, số trang từ 3.3 trở đi cộng 58. Link Drive của từng hình không đổi.
- Figure 21 [Database Design](diagrams/06-database/Database-Diagram.drawio): vẽ lại bằng [build_db_diagram.py](diagrams/06-database/build_db_diagram.py) từ snapshot mới ([refresh_schema.py](diagrams/06-database/refresh_schema.py), head `20261215_0141`): 92 bảng, 975 cột, 128 khoá ngoại; thêm 9 bảng mới vào bố cục; tên hiển thị PascalCase (bảng số nhiều, khoá chính dạng `ResearchRunID`), snapshot giữ tên database. refresh_schema đọc được tên bảng khai báo qua hằng số trong migration. PNG render từ SVG bằng rsvg-convert vì draw.io xuất PNG bị cắt. [rule.md](diagrams/06-database/rule.md), [README.md](diagrams/06-database/README.md) cập nhật quy ước tên.
- Docx: thay ảnh Figure 21, caption đổi từ "Physical ERD" thành "Database Design"; thêm dòng "Link ERD" dưới caption trỏ tới sơ đồ dbdiagram chỉ gồm 69 bảng có quan hệ (bỏ 23 bảng không có khoá ngoại nào; chỉ để tham khảo, ảnh trong report sinh từ code và đủ 92 bảng). File Drive đổi tên Database-Diagram.png thành Database-Design.png và tải ảnh mới làm phiên bản mới, giữ nguyên ID.
- Không sửa BRD/PRD/Use Case Spec vì chỉ đổi vị trí hình và tên caption trong report, không đổi yêu cầu.
- Validation: caption liền mạch 1 đến 102; render PDF bằng LibreOffice, xem trang 206 và 231, số trang heading khớp mục lục; `git diff --check` sạch.

## 2026-12-15 — Report 7 LOGOS: vẽ lại System Overview theo tầng UML 2, gộp hình Workspace

- Mục đích: hình System Overview trông như AI vẽ và lệch các diagram UML 2 khác; Guideline Report 4 mục 1.1–1.2 chỉ cần component diagram, một hình chi tiết khối lõi và deployment diagram.
- Figure 15 [System Architecture](diagrams/04-system-overview/System-Architecture-Diagram.drawio): vẽ lại theo tầng, mỗi tầng là package «layer», khối «component» có icon màu thương hiệu, connector ghi giao thức và sync/async.
- Figure 16 [Workspace Architecture](diagrams/04-system-overview/Workspace-Architecture.drawio) (mới, [build_workspace_architecture.py](diagrams/04-system-overview/build_workspace_architecture.py)): gộp AI Research Architecture và Harness Core Architecture; số phase/bước lấy theo code (Data 9 phase, Execution 5 phase) và phần chữ đã chốt.
- Hai builder dùng chung [uml_layers.py](diagrams/04-system-overview/uml_layers.py); [rule.md](diagrams/04-system-overview/rule.md) và [README.md](diagrams/04-system-overview/README.md) cập nhật.
- Docx [FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx): thay ảnh Figure 15, 16; caption Figure 16 thành "Workspace Architecture" và viết lại câu mô tả; bỏ ảnh, caption và đoạn mô tả Harness Core; câu "Outside the system" của Figure 15 theo bố cục mới; đánh số lại từ Figure 18 trở đi (giảm 1, tổng 102 hình) kể cả tham chiếu trong chữ.
- Drive: bỏ thư mục riêng "7. Report 7 LOGOS Figures" (đã xoá vĩnh viễn). 92 hình có link trong docx được đưa về đúng thư mục loại của nó (gốc Diagram, 2. Class Diagram, 3. Screen Flow, 4. Sequence Diagram/01–08, 5. State Diagram, 6. Business Flow): 77 hình trùng tên được tải lên dạng phiên bản mới (giữ ID và tên file cũ), 15 hình chưa có file được thêm mới vào thư mục tương ứng. 110 link chú thích trong docx trỏ sang các file này; 92 link mở được khi chưa đăng nhập (HTTP 200), hash SHA-256 của Figure 7, 15, 16, 91 trên Drive khớp ảnh trong docx. File của Figure 16 đổi tên từ "AI-Research-Architecture.png" thành "Workspace-Architecture.png" (giữ ID, link không đổi).
- Validation: `xmllint --noout` hai drawio; draw.io CLI xuất PNG và xem từng hình; caption đánh số liền 1–102; `git diff --check` sạch.

## 2026-12-15 — Report 7 LOGOS: bỏ tên 9Router, gọi chung là model provider

- Mục đích: 9Router chỉ là cổng gọi model, không phải một thành phần của hệ thống, nên tài liệu không nêu tên riêng nữa.
- Phần chữ ([FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx)): 4 chỗ (mô tả tầng AI, đoạn giải thích kết nối, mô tả agent của Workspace, mục yêu cầu môi trường) đổi sang "model provider" hoặc bỏ phần "through 9Router".
- Hình: Figure 1 (actor "Model Provider", luồng "Model provider configuration requests"), Figure 5 (actor "AI Provider"), Figure 15, 16, 17 (khối "Model Provider"). Builder, drawio, HTML, functional_scope.json, README và rule.md trong [12-context](diagrams/12-context/), [01-use-case](diagrams/01-use-case/), [04-system-overview](diagrams/04-system-overview/) đã đồng bộ; chạy lại builder ra đúng file nguồn.
- Figure 15: ô Question & Hypothesis đổi "Six phases" thành "Seven phases" cho khớp Figure 16 và phần chữ; ô Experiment Design đổi "S1–S9" thành "Nine steps" (builder và drawio đồng bộ). Ảnh tải lên Drive là "Figure 015 - System Architecture Overview (v4).png", link caption Figure 15 trỏ sang ảnh này.
- Kiểm tra: không còn "9Router" trong docx và nguồn diagram (trừ report/ và 11-optional); `git diff --check` sạch.
- Drive: tải Figure 1, 5, 15, 16 (v3) và Figure 17 (v2) lên thư mục "7. Report 7 LOGOS Figures"; link caption 5 hình trỏ sang ảnh mới, cả 5 link mở được khi chưa đăng nhập.

## 2026-12-15 — Report 7 LOGOS: vẽ lại các hình còn theo luồng cũ, đổi tên UC-41

- Mục đích: cho các hình trong [FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx) khớp phần chữ đã viết lại và code BE đang chạy; bỏ nhãn dạng mã máy trong hình.
- Phần chữ: UC-41 đổi tên thành "Write conclusions and assemble the research package" (tiêu đề và bảng tóm tắt); đoạn mở đầu 4.2.7, mục 4 và 2 của phần mô tả Figure 16 viết theo năm bước Execution và bảy phase Question; caption Figure 86 đổi thành "Open the Sealed Holdout Once and Write Conclusions".
- Hình vẽ lại, giữ kiểu vẽ cũ:
  - Figure 1 [Context](diagrams/12-context/System-Context-Diagram.drawio), Figure 15 [System Architecture](diagrams/04-system-overview/System-Architecture-Diagram.drawio): Platform Operator thành Platform Admin.
  - Figure 2 [WF-01](diagrams/14-business-flow/Business-Flow-WF-01.drawio): ba bước cuối theo luồng Execution mới.
  - Figure 5 [Use Case](diagrams/01-use-case/AI-Research-Experimentation-Platform-Use-Case.drawio): tên UC-41 mới.
  - Figure 7 và 9 [State Machine](diagrams/09-state-machine/State-Machine-Diagrams.drawio), [Link](diagrams/09-state-machine/State-Machine-Workspace.drawio): tên trạng thái và nhãn transition viết chữ thường đọc được thay cho tên hàm; Run giữ đúng code (Running và bốn trạng thái kết thúc).
  - Figure 10–14 [Screen Flow](diagrams/02-screen-flow/Screen-Flow-Diagram.drawio): Workspace, Workspace Run, Result theo Screen Matrix; hai tab admin đổi tên theo caption, bỏ hai tab cũ Tenant Admin, Platform Operator.
  - Figure 16 [AI Research Architecture](diagrams/04-system-overview/AI-Research-Architecture.html): Nine phases, Seven phases, Nine steps, Execution Five steps.
  - Figure 30 [Flowchart](diagrams/15-flowchart/Flowchart-Research-Pipeline.drawio): bỏ mã S1–S9.
  - Figure 84–86 [Sequence Execution](diagrams/08-sequence/05-research-engines/Sequence-Diagrams-Workspace-Design-Execution.drawio): theo UC-39, UC-40, UC-41, UC-42 hiện hành.
- Builder đồng bộ: build_state_v2.py, build_business_flows.py, build_role_tabs.py, build_ai_research_architecture.py, build_flowchart.py, sequence_flows.py, build_system_architecture.py, build_context_diagram.py; validate_states.py so tên trạng thái không phân biệt hoa thường và gạch dưới.
- Còn mở: Phần chữ (P631, bảng vòng đời) vẫn có trạng thái Waiting for approval cho Run, trong khi code chỉ đặt trạng thái này cho Agent Session; Task Inbox vẫn có trong Screen Matrix và bảng UI; bản Google Doc chưa cập nhật.
- Drive: 16 ảnh vẽ lại (Figure 1, 2, 5, 7, 9–16, 30, 84–86) đã tải lên thư mục "7. Report 7 LOGOS Figures" với hậu tố "(v2)"; link caption của 16 hình trong docx trỏ sang ảnh mới. Ảnh cũ trên Drive giữ nguyên, không xoá.
- Validation: draw.io CLI xuất PNG và xem từng hình; so ảnh mới với ảnh cũ (Context, System Architecture, Use Case chỉ đổi đúng vùng chữ); `validate_states.py` PASS, `validate_sequence_groups.py` PASS; builder WF-01, Flowchart, Screen Flow, AI Research dựng lại trùng file trước khi sửa; render PDF bằng LibreOffice (323 trang), xem trang Figure 11–14 và 86; so dump Phần I–II không đổi; cập nhật mục lục (91 mục); `git diff --check` sạch.

## 2026-12-15 — Report 7 LOGOS: viết lại phần chữ Part III–VII theo code dev mới

- Mục đích: sau khi pull code dev (backend logos đến cd10a61d), report được viết lại thành tài liệu mô tả hệ thống, không ánh xạ code, không mã máy. Execution Workspace đã chạy thật (nhận, chạy, xác nhận, đọc kết quả, đóng gói) nên bỏ các câu "chưa hoàn thành".
- Nội dung chính: bảng tóm tắt UC và 27 bảng đặc tả UC (UC-17, 24–34, 36–46, 48, 57) theo đúng tên UC mới; Project Manager khóa Protocol; người gửi yêu cầu chấp nhận Link (BR-07, UC-43); bỏ Research Case, Run Studio, AI PI, preset, Decision Inbox, Evidence Bundle, Dataset Snapshot, Hypothesis Set; FR về chế độ làm việc (guided, together, auto) và các quyết định dành cho người; vòng đời Run (Running, Waiting for approval, Waiting for budget, Completed, Failed, Stopped, Abandoned), bỏ hai dòng trạng thái trùng; quyền AI đọc dữ liệu theo phân loại dataset (BR-13, FR-75, FR-93, C-02, bảng AI); Part IV module, thực thể, AI component; Part VI cấu hình, xử lý lỗi; Part VII giới hạn và AI usage; câu mở đầu Phụ lục A. Phần I, II và hình không đổi. Mã UC/FR/BR và số dòng giữ nguyên, trừ hai dòng trạng thái trùng.
- Rà lần hai: bỏ phần còn sót của mô hình cũ (contract item, Auto/Do Then Review/Must Ask, exploration lane, tried ledger, disclosure, AI autonomy) ở FR-27, 32, 33, 50, 58, 59, 129–141, 149, 150, 153, 171, 172, 175, 176, MSG-28, 33, 37, 38 và các bảng liên quan; vòng review tối đa ba lượt mỗi Run; bỏ trạng thái Waiting for budget cho khớp LI-03 ở Phần I; đổi Platform Operator thành Platform Admin trong Part III–VII. Giữ các FR benchmark vì bộ đánh giá vẫn có trong code. Sửa dòng Execution trong bảng tổng quan Workspace và đoạn mở đầu 4.3.9 theo năm bước đang chạy; 4.3.7 ghi đúng bảy phase của Question Workspace. Rà luồng đọc cho hội đồng: bước Execution trong WF-01 (mục 4.1) và bước 18–21 của WF-01 ở Phần VI viết theo luồng chạy thử, mở holdout một lần, đọc kết quả theo họ giả thuyết, viết kết luận và đóng gói nghiên cứu; phần giới thiệu SRS nêu thêm gói nghiên cứu trong các đầu ra chính.
- File: [deliverables/FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx). Không có BRD/PRD/Use Case Spec riêng cần sửa.
- Còn mở: Figure 2 (WF-01) có thể còn bước Execution cũ; hình state machine và sequence diagram có thể còn trạng thái hoặc tên cũ; bảng mô hình dữ liệu (Research Case, Stage Run, Analysis Plan Lock) giữ nguyên vì thực thể còn trong code; Phần I mục 5.2 vẫn nói dữ liệu không bao giờ tới AI; Project Explore chưa đưa vào report; bản Google Doc chưa cập nhật.
- Validation: so dump Phần I–II trước và sau, không đổi; quét lại từ ngữ hệ thống cũ, mã máy và gạch dài trong Part III–VII; render PDF bằng LibreOffice (324 trang) và xem trang UC-39; cập nhật số trang mục lục (91 mục); `git diff --check` sạch.

## 2026-12-13 — Report 7 LOGOS: vẽ dọc Figure 2, 3, 4 để đọc được khi in

- Mục đích: ba hình Business Flow (WF-01, WF-02, WF-03) là hình ngang rất dài nên khi co vào khổ A4 chữ quá nhỏ. Đã xếp lại theo chiều dọc, mỗi vai trò một cột, chữ lớn hơn, mỗi hình gần trọn một trang. Các bước, nhãn và thứ tự giữ nguyên; các hình khác không đổi.
- File: [deliverables/FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx), [Business-Flow-WF-01.drawio](diagrams/14-business-flow/Business-Flow-WF-01.drawio), [Business-Flow-WF-02.drawio](diagrams/14-business-flow/Business-Flow-WF-02.drawio), [Business-Flow-WF-03.drawio](diagrams/14-business-flow/Business-Flow-WF-03.drawio), [build_business_flows.py](diagrams/14-business-flow/build_business_flows.py), [rule.md](diagrams/14-business-flow/rule.md). Nội dung nghiệp vụ không đổi nên không sửa BRD/PRD/Use Case Spec.
- Mục lục: số trang từ 4.2 trở đi đã cập nhật theo bản mới.
- Validation: chạy lại builder (hình Experiment Design không đổi), render PDF bằng LibreOffice và xem trang 53–60; `git diff --check` sạch. Đã tải ba ảnh dọc lên thư mục "7. Report 7 LOGOS Figures" trên Drive và đổi link chú thích Figure 2, 3, 4 sang ảnh mới; ảnh ngang cũ vẫn giữ trên Drive.

## 2026-12-13 — Report 7 LOGOS: bảng tổng quan Workspace theo đúng kiểu bảng chung

- Mục đích: bảng tổng quan bốn Workspace ở đầu phần 4. Functional Requirements thiếu viền và nền tiêu đề, cỡ chữ nhỏ hơn các bảng khác. Đã đổi sang cùng kiểu với bảng use case (viền đen, nền tiêu đề hồng nhạt, cỡ chữ 12, lặp tiêu đề khi sang trang) và tách tiêu đề 4.1 khỏi đáy bảng. Mục lục: số trang từ 4.1 trở đi tăng một trang, đã cập nhật.
- File: [deliverables/FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx). Chữ trong bảng giữ nguyên, nội dung nghiệp vụ không đổi nên không sửa BRD/PRD/Use Case Spec.
- Validation: so chữ trong bảng trước và sau khi sửa, render PDF bằng LibreOffice và xem trang 51–53, đối chiếu lại số trang mục lục; `git diff --check` sạch.

## 2026-12-12 — Report 7 LOGOS: link Drive cho từng hình

- Mục đích: mỗi chú thích hình trong bản LOGOS trỏ đúng tới ảnh của chính hình đó trên Drive. Trước đó các chú thích còn link chép từ bản cũ, nhiều hình dùng chung một link (ví dụ toàn bộ sequence trỏ cùng một file).
- Drive: tạo thư mục "7. Report 7 LOGOS Figures" trong thư mục Diagram dùng chung, tải lên 93 ảnh đúng như ảnh trong report (đặt tên theo số hình); quyền xem kế thừa từ thư mục cha. Ảnh cũ trên Drive giữ nguyên.
- File: [deliverables/FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx). Không đổi nội dung nghiệp vụ nên không sửa BRD/PRD/Use Case Spec.
- Validation: đối chiếu 93/93 chú thích có link riêng; mở thử link khi chưa đăng nhập trả về 200; `git diff --check` sạch.

## 2026-12-12 — Report 7 LOGOS: sửa mục lục

- Mục đích: mục lục bấm được và trỏ đúng mục. Ba mục trỏ sai (Acknowledgement, 4.1 Business Flows, 3.3 WF-03) đã nối lại vào đúng tiêu đề; sửa "5.3 Limitations & Exclusions" thành 5.2 theo tiêu đề thật; thêm mục "Appendix A. Detailed Sequence Diagrams"; cập nhật toàn bộ số trang theo bản render.
- Bỏ đoạn trống còn sót ngay sau mục lục (hiện thành vệt nhỏ dưới dòng Appendix A); số trang và link mục lục không đổi.
- File: [deliverables/FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx). Không đổi nội dung nghiệp vụ nên không sửa BRD/PRD/Use Case Spec.
- Validation: render PDF bằng LibreOffice, đối chiếu 91 mục với trang của tiêu đề; chạy lại lần hai không còn thay đổi; `git diff --check` sạch.

## 2026-12-12 — Report 7 LOGOS: làm rõ từng Workspace, nhất là Experiment Design

- [FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx): thêm đoạn và bảng tổng quan 4 Workspace đầu III 4; đổi tên 4.3.6–4.3.9 theo tên Workspace; 4.3.8 liệt kê 9 bước Design và thêm Activity Diagram Experiment Design; State Machine Project thay bằng Protocol (4.4.2); viết lại WF-01 (Workspace độc lập, nối bằng Link); sửa luồng chính UC-33; tách 4.2.5 thành 4.2.5–4.2.7 theo Workspace và chuyển UC Ask the Design Assistant về Design (UC-38, các UC 38–41 cũ thành 39–42); tách Phụ lục A.5 thành A.5–A.8; VI 3.1 chia hướng dẫn theo từng Workspace; bỏ mã bước dạng S1–S9 khỏi report. Execution viết theo thiết kế đích trong [docs/logos](docs/logos/).
- Diagram mới: [Business-Flow-Experiment-Design](diagrams/14-business-flow/Business-Flow-Experiment-Design.drawio) (trong [builder](diagrams/14-business-flow/build_business_flows.py), dựng theo chiều dọc để vừa trang), trang Protocol trong [State-Machine-Workspace.drawio](diagrams/09-state-machine/State-Machine-Workspace.drawio) và PNG [13-Protocol.png](diagrams/09-state-machine/13-Protocol.png); xuất [12-Link.png](diagrams/09-state-machine/12-Link.png) với mũi tên withdraw từ approved vào cạnh dưới. Đồng bộ mã UC mới trong [Use Case drawio](diagrams/01-use-case/AI-Research-Experimentation-Platform-Use-Case.drawio), [sequence_flows.py](diagrams/08-sequence/sequence_flows.py) và [report7-logos-uc-map.md](deliverables/report7-logos-uc-map.md).
- Validation: `validate_states.py` PASS (thêm trang Protocol), `validate_sequence_groups.py` PASS; render docx sang PDF và xem trang bảng tổng quan, Hình 6 (bản dọc, chiếm một trang), Hình 8; build lại WF-01..03 không đổi; quét không còn mã máy dạng S1–S9 hay snake_case; `git diff --check`.

## 2026-12-12 — Report 7 bản LOGOS Workspace và diagram theo code đang chạy

- Mới: [FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx), bản riêng để so sánh; [FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx) giữ nguyên. Nội dung theo hệ thống LOGOS đang chạy (Project > Workspace > Workspace Run, Link do requester chấp nhận sau khi PM duyệt), bỏ hẳn phần viết bài báo (mục 4.3.10 cũ), đánh lại mã FR-01..216, NS, NFR, ADR theo thứ tự. Bản đối chiếu use case: [report7-logos-uc-map.md](deliverables/report7-logos-uc-map.md).
- Hình trong bản LOGOS (102 hình): thêm State Machine Link, [Harness Core](diagrams/04-system-overview/Harness-Core-Architecture.drawio) (vẽ lại 6 tầng theo code, IV 1.1), [Package Frontend](diagrams/05-package/Package-Diagram-Frontend.drawio) (tách khỏi [Package Backend](diagrams/05-package/Package-Diagram.drawio), IV 1.5) và Phụ lục A gồm 63 sequence chi tiết chia 8 nhóm; bỏ State Machine Agent Session và Sequence Dry Run; đánh lại số hình và sửa tham chiếu trong thân bài.
- Sequence ([sequence_flows.py](diagrams/08-sequence/sequence_flows.py), [build_sequence_groups.py](diagrams/08-sequence/build_sequence_groups.py)): vẽ lại 71 luồng theo Workspace/Link/Release Manifest, gộp hai lifeline Researcher ở luồng Link, [report7](diagrams/08-sequence/report7/Sequence-Diagrams-Report7.drawio) còn 5 trang; xuất lại toàn bộ PNG và xoá 32 PNG tên luồng cũ.
- Cập nhật theo code các diagram Use Case, ERD, Database, Class, State Machine, Context, System Overview, Flowchart, Business Flow WF-01..03; thêm validator cho Sequence, State, Class, ERD. Xoá Business Flow Overall (drawio, PNG, mục trong [builder](diagrams/14-business-flow/build_business_flows.py) và [rule.md](diagrams/14-business-flow/rule.md)).
- Không đổi BRD/PRD/Use Case Spec trong `docs/`: thay đổi nằm ở diagram và bản Report 7 LOGOS.
- Validation: `validate_sequence_groups.py` PASS (229 tên hàm), `validate_states.py` PASS, `validate_workspace_classes.py` và `validate_erd.py` không lỗi hình học; builder Business Flow cho drawio WF trùng hash bản trước; render docx sang PDF (317 trang) và xem các trang Hình 17, 20, 60; `git diff --check`.

## 2026-12-12 — Diagram: Sequence theo tên hàm backend, State Machine UML, gộp các folder v2

- Sequence nhóm 01–08 ([sequence_flows.py](diagrams/08-sequence/sequence_flows.py), [builder](diagrams/08-sequence/build_sequence_groups.py)): message lấy tên hàm thật trong `management` và các engine `stages/*` của LOGOS (ví dụ `create_project`, `add_project_member`, `create_dataset_with_version`, `stop_research_run`, `raise_run_budget`, `export_package`, `collect_inbox`, `put_model`); thao tác của người dùng trong stage đi qua `answer_stage_gate`; kiểm tra quyền admin dùng `require_platform_admin` / `require_tenant_admin`. Vẽ lại theo code các luồng: duyệt chi thêm (cảnh báo ngân sách rồi tăng budget hoặc dừng run), huỷ lời mời (`remove_project_member`), cấp/thu Tenant Admin (`set_member_role`, không có bước duyệt thứ hai), tải artifact (không có so sánh phiên bản), tích hợp thông báo (`update_project_settings` + `change_my_preferences`).
- Bỏ 4 tab không có trong code: Configure Action Policy, Handle Must-Ask and Tentative Decisions, Confirm or Overturn Tentative Decision (nhóm 06) và Run Reviewer Benchmark (nhóm 08), cùng PNG của chúng; bỏ 3 PNG Local Node cũ ở nhóm 03 và PNG trùng số `15-Review-and-Approve-a-Research-Dossier.png` ở nhóm 04. Figure 26–30 ([report7](diagrams/08-sequence/report7/Sequence-Diagrams-Report7.drawio)) build lại vì giãn khoảng cách guard của fragment.
- [State Machine](diagrams/09-state-machine/State-Machine-Diagrams.drawio): nhãn transition theo `trigger [guard] / effect`, choice node dùng guard thật và `[else]`, trang Data Management vẽ vòng đời duyệt dataset (pending, approved, rejected), trang Research Engines gom 7 transition "new upstream version" vào một composite state; sửa qua [fix_state_uml.py](diagrams/09-state-machine/fix_state_uml.py) do [build_state_v2.py](diagrams/09-state-machine/build_state_v2.py) gọi. Xuất lại PNG Activity 01–08 và [Sign-In example](diagrams/10-activity/Sign-In-With-Email-Code-example.png).
- Gộp mọi thư mục `v2`/`v3` vào thư mục chính của từng loại diagram, mỗi loại còn một bản: lấy bản v2 (bản đang dùng trong Report 1–7) cho Screen Flow, Conceptual ERD (kèm bản chi tiết v3), System Overview, Package, Class, State Machine, Context; giữ bản chính đã sửa UML cho Use Case, Sequence, Activity. Sửa đường dẫn tương đối trong các builder đã chuyển và cập nhật [diagrams/README.md](diagrams/README.md). Builder Deployment và Context không còn khớp file drawio (drawio đã chỉnh sau lần build cuối) nên giữ nguyên drawio.
- Không đổi BRD/PRD/Use Case Spec: chỉ đổi tên message, ký hiệu UML và vị trí file diagram.
- Validation: build lại 8 nhóm Sequence và report7, xuất PNG bằng draw.io CLI, xem trực quan nhóm 01 (5 trang), nhóm 02 trang 4, nhóm 05 trang 8 và các trang State Machine; chạy lại các builder sau khi gộp (ERD, ERD chi tiết, State, Package cho kết quả trùng file hiện có); đối chiếu ảnh trong Report 1–7 docx để chọn bản giữ lại; `git diff --check`.

- Business Flow Overall và [Verification Flow](diagrams/13-management/Verification-Flow.drawio): guard dạng `[điều kiện]` / `[else]`, thêm initial node và final node cho mọi nhánh.
- [Flowchart Research Pipeline](diagrams/15-flowchart/Flowchart-Research-Pipeline.drawio): đổi Yes/No thành guard thật, decision node để trống, thêm initial node và final node sau mỗi nhánh dừng ([builder](diagrams/15-flowchart/build_flowchart.py)).
- Mới: [State-Machine-Workspace.drawio](diagrams/09-state-machine/State-Machine-Workspace.drawio) gồm 3 trang (Workspace Object, Stage Handoff, Agent Session), dựng bằng [build_workspace_states.py](diagrams/09-state-machine/build_workspace_states.py) theo code nhánh feat/question-core; PNG 09–11 trong cùng folder.
- [Class Diagram](diagrams/07-class/Class-Diagram-Authentication-Account.drawio) 8 trang: tên thuộc tính, phương thức và tham số đổi sang snake_case theo backend (tên class và kiểu giữ PascalCase); sửa trực tiếp trong drawio để giữ layout chỉnh tay, đồng bộ [class_model.py](diagrams/07-class/class_model.py) và Mermaid; builder thêm mũi tên generalization cho Mermaid; xuất lại 8 PNG.
- Class Diagram: xoá ActionPolicyService, PolicyRule, các hàm `change_policy`, `configure_integration`, `test_integration`, `remove_integration` và các quan hệ đi kèm (không có trong code); bỏ IntegrationService và ConfigVersion khỏi các trang chỉ dùng chúng cho các quan hệ đã xoá.
- Class Diagram (AI Principal Investigator): xoá luồng tentative/overturn gồm OverturnMetricService, enum ActionLevel, các hàm `confirm_tentative`, `overturn`, `decide_tentatively` và quan hệ đi kèm.
- [Use Case](diagrams/01-use-case/AI-Research-Experimentation-Platform-Use-Case.drawio): ký hiệu đã đúng quy tắc (actor không phải người dạng «actor», «extend»/«include» nét đứt, generalization chỉ giữa actor); xoá 3 use case không còn trong hệ thống: Run reviewer benchmarks, Confirm or overturn a tentative decision, Set preset and presence; xuất lại PNG.
- [Screen Flow](diagrams/02-screen-flow/Screen-Flow-Diagram.drawio) 5 tab theo vai trò: mỗi mũi tên có nhãn sự kiện hoặc điều kiện (`select project`, `[no access]`...), nhãn đặt sát màn hình đích, nới khoảng cách để nhãn không chạm khung ([build_role_tabs.py](diagrams/02-screen-flow/build_role_tabs.py)); xuất lại 5 PNG. Các tab Navigation cũ giữ nguyên.
- Context ([System-Context-Diagram.drawio](diagrams/12-context/System-Context-Diagram.drawio)): bỏ luồng "Known-outcome benchmark results", đổi nhãn "Research approval decisions" và "Research run metrics" cho khớp việc xoá overturn và benchmark reviewer; export lại PNG. Package và Deployment đã đúng rule.md của từng thư mục (folder package, dependency «use» nét đứt; node «device»/«executionEnvironment»/«artifact», mọi communication path có giao thức) nên không sửa. Sửa số luồng trong [rule.md](diagrams/12-context/rule.md) và [README.md](diagrams/12-context/README.md) từ 69 thành 64 (bỏ 4 luồng FE-12 Local Node và luồng benchmark).
- Activity ([Activity-Diagrams.drawio](diagrams/10-activity/Activity-Diagrams.drawio), trang AI Principal Investigator): bỏ nhánh tentative/overturn và bước policy floor/ceiling, luồng còn lại là tạo decision inbox, Researcher duyệt, `[approve]`/`[else]` có final node riêng; export lại `06-AI-Principal-Investigator.png`.
- Sequence ([Sequence-Diagram-Sign-In-With-Email-Code.drawio](diagrams/08-sequence/Sequence-Diagram-Sign-In-With-Email-Code.drawio)): lifeline đổi thành `: User`, `: Web App`, `: Database`; message đổi sang snake_case (`request_email_code`, `request_code`, `sign_in_with_code`, `verify_code`, `send_code`); export lại PNG.
- Dọn phần còn sót của policy, integration, benchmark, presence và overturn:
  - ERD ([03-conceptual-erd](diagrams/03-conceptual-erd/)): bỏ `PolicyRule`, `PolicyException`, `ConfigVersion`, `SettingDefinition`, `EffectiveConfigSnapshot` và quan hệ của chúng ở cả 4 file, rồi dàn lại bố cục bằng builder: Conceptual và Portrait chạy `build_erd.py` trên model LOGOS đã lọc 5 entity (còn 86 entity, 103 quan hệ), Business và Business-Detailed chạy `build_business_erd.py` (đã bỏ 5 entity khỏi `KEEP`/`MERGE`/nhóm); export lại 2 PNG Conceptual. Cập nhật số thực thể/quan hệ trong [rule.md](diagrams/03-conceptual-erd/rule.md) và [README.md](diagrams/03-conceptual-erd/README.md).
  - Class ([Class-Diagram-Authentication-Account.drawio](diagrams/07-class/Class-Diagram-Authentication-Account.drawio), [class_model.py](diagrams/07-class/class_model.py)): bỏ `IntegrationService`, `BenchmarkService`, `ConfigVersion`, `NotificationChannel`, ref `IndependentReviewService`/`Harness` ở trang Administration, các operation `configure(... ConfigVersion)`, `set_presence`, `run_benchmark`; `configure_engine` trả `void`; chạy lại Mermaid, export lại PNG.
  - State AI PI ([State-Machine-Diagrams.drawio](diagrams/09-state-machine/State-Machine-Diagrams.drawio)): bỏ chuyển `researcher overrides`, đổi trạng thái `Overridden` thành `Decided by researcher`; đồng bộ `build_state_v2.py`.
  - Business Flow WF-02: nhãn thành "Record the decision or approval".
  - System Architecture v2: bỏ Integration Worker và Google Drive (chỉ nối với worker); chạy lại builder.
  - Giữ bảng `integration_secrets` trong Database diagram vì có trong code.
- ERD: sửa cách đặt nhãn quan hệ trong [build_erd.py](diagrams/03-conceptual-erd/build_erd.py): nhãn chỉ nằm trên một đoạn thẳng của chính đường nó, không đè điểm gấp, điểm giao hay chân quạ; nhãn ngắn nằm ngang, nhãn không đủ chỗ trên đoạn dọc thì xoay dọc theo dây. Giãn `RANKSEP` 0.95 → 1.4, `NODESEP` 0.8 → 0.9. Dựng lại 4 ERD, export lại 2 PNG Conceptual. Nhãn nào không có chỗ trống thì builder giữ vùng nhãn đó cho riêng dây của nó rồi đi dây lại (tối đa 10 vòng). Builder gộp các điểm gấp trùng hoặc thẳng hàng để nhãn không rơi vào đoạn quá ngắn, và chỉ tránh phần dây sát chân chim ở hai đầu. Bản Business Detailed giãn ranksep 0.8 → 1.0 trong `build_business_erd.py`. Cả 4 ERD còn 0 nhãn bị dây khác cắt, đã xem lại toàn bộ ảnh.
- Không sửa BRD/PRD/Use Case Spec và Report docx: đợt này chỉ cập nhật diagram.
- Validation: quét quy tắc UML toàn bộ `diagrams/*/*.drawio` (trừ 11-optional) không còn vi phạm; render PNG bằng draw.io CLI và kiểm tra bằng mắt.

## 2026-12-11 — Diagram: sửa theo UML 2 và khôi phục các folder đã xoá

- Sửa theo quy tắc UML 2 trong Guideline v1.3 mục 09–10: Business Flow WF-01/02/03 ([builder](diagrams/14-business-flow/build_business_flows.py)) dùng guard trong ngoặc vuông, final node bullseye, mọi nhánh kết thúc, không chồng đường; [Use Case](diagrams/01-use-case/AI-Research-Experimentation-Platform-Use-Case.drawio) đổi actor ngoài thành «actor» hình chữ nhật, quan hệ use case con thành «extend»; Sequence Figure 26–30 ([report7](diagrams/08-sequence/report7/Sequence-Diagrams-Report7.drawio)) dùng lifeline `: Name` và tên hàm thật của backend LOGOS; [Activity](diagrams/10-activity/Activity-Diagrams.drawio) (cả v2 và Sign-In example) đổi `[Yes]/[No]` thành guard thật và `[else]`, final node `shape=endState` (PNG Activity xuất lại trong mục ngày 2026-12-12).
- Khôi phục các folder diagram bị xoá ở commit 52c2767 (lấy từ b88c817); bỏ thư mục `diagrams/no-local-node` vì là bản cũ trùng các folder gốc, giữ hai script `export_page.py`, `rm_cells.py` ở `diagrams/`.
- Không đổi BRD/PRD/Use Case Spec: chỉ sửa ký hiệu và tên trong diagram.
- Validation: xuất PNG bằng draw.io CLI và xem lại hình WF-01/02/03, Use Case, Figure 26/28/29, các trang Activity mẫu; quét heuristic toàn bộ `.drawio`; `git diff --check`.

## 2026-12-06 — Report 1–7: lịch theo Hội đồng 07/12/2026, bảng full width, căn lề ô bảng

- Lịch dự án tính lại theo Hội đồng ngày 07/12/2026 (bỏ Council 1.1/1.2): bảy iteration trong 13 tuần (07/09–06/12/2026), It7 một tuần 30/11–06/12, xoá It8; WBS 5.6 và 6.2 chuyển sang It6, It7 gồm 2.5, 5.7–5.8, 6.3–6.5. Gate Review 2 (Weeks 8–9) chuyển từ It5 sang It4 cho khớp cửa sổ 26/10–08/11. Sửa theo các câu 15 tuần ở QO-10, mục tiêu milestone, rủi ro Project Delivery và ràng buộc tiến độ ([Report 2](deliverables/FA26SE115_Report2.docx), [Report 3](deliverables/FA26SE115_Report3.docx), [Report 7](deliverables/FA26SE115_Report7.docx)).
- Report 7 VII.1: mục tiêu milestone đổi "12-week" thành "13-week", availability 99% thành 99.5% cho khớp QO-09. [Report 6](deliverables/FA26SE115_Report6.docx) và Report 7: ngày viết kiểu 2026-12-04, 2026-12-03 đổi sang DD/MM/YYYY.
- Mọi bảng sau trang bìa rộng bằng phần chữ, sát lề trái (giãn cột theo tỉ lệ); dòng tiêu đề căn giữa, các dòng còn lại căn trái; bảng Record of Changes cũng full width.
- Không đổi BRD/PRD/Use Case Spec; tổng WBS 165 PD giữ nguyên.
- Validation: build lại 7 report, xuất PDF Report 2 xem bảng lịch, bảng QO và WBS; tìm lại để chắc không còn "15-week", "12-week", "Council 1.x" và ngày kiểu ISO; `git diff --check`.

## 2026-12-06 — Report 2/5/7: lịch iteration theo mốc Hội đồng và Record of Changes không đổi phạm vi

- [Report 2](deliverables/FA26SE115_Report2.docx) và [Report 7](deliverables/FA26SE115_Report7.docx) chương II, Schedule & Iterations: thêm WBS 1.4 vào It3 và 1.5 vào It4 (trước đây không có trong iteration nào); chuyển 6.2 từ It6 sang It7; dồn kiểm thử cuối, deploy và tài liệu (6.2–6.5) vào It7 để xong trước Council 1.1 (tuần 14); It8 chỉ còn báo cáo cuối, slide bảo vệ, tập demo và bàn giao; nới cột Dates để năm không bị ngắt dòng; bỏ dấu chấm thừa "Section 2..".
- [Report 5](deliverables/FA26SE115_Report5.docx) và Report 7, Test Milestones: ngày đổi sang DD/MM/YYYY như các phần khác.
- Record of Changes R1, R3, R6: viết lại 4 dòng sau baseline tuần 6 thành cập nhật tài liệu (A/D đổi thành M), giữ ngày và người theo commit.
- Không đổi BRD/PRD/Use Case Spec; lịch và WBS chỉ đổi phân bổ iteration, tổng 165 PD giữ nguyên.
- Validation: build lại 7 report, xuất PDF Report 2 xem bảng lịch; `git diff --check`.

## 2026-12-06 — Tách Report 7 thành Report 1–6 và thêm Record of Changes

- Tạo [FA26SE115_Report1.docx](deliverables/FA26SE115_Report1.docx), [Report2](deliverables/FA26SE115_Report2.docx), [Report3](deliverables/FA26SE115_Report3.docx), [Report4](deliverables/FA26SE115_Report4.docx), [Report5](deliverables/FA26SE115_Report5.docx), [Report6](deliverables/FA26SE115_Report6.docx): mỗi file lấy đúng một chương I–VI của Report 7, giữ nguyên nội dung; trang bìa đổi tên report theo template v2; thêm "I. Record of Changes", chương nội dung đánh số "II." như template; mục lục chỉ giữ dòng của chương đó, số trang tính lại theo bản render.
- Bảng Record of Changes lấy khung từ template v2 (Date, A*/M/D, In charge, Change Description, 4 dòng trống cuối). Mỗi dòng ứng với một commit thật trong repo, ngày theo commit, xếp theo mốc Review 1, Review 2 và Hội đồng trong tài liệu hướng dẫn. Report 7 ([FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx)) thêm mục Record of Changes trước Acknowledgement và một dòng mục lục; các số trang còn lại dời +1.
- Đổi tên file Report 7 từ FA26SE115_Report7_Final.docx thành FA26SE115_Report7.docx và cập nhật link trong changelog; bỏ thư mục deliverables/reports-v2/ (bản R1–R7 cũ ngày 2026-12-03).
- Không đổi BRD/PRD/Use Case Spec vì chỉ tách và bổ sung bảng lịch sử.
- Validation: chuyển 7 file sang PDF bằng LibreOffice, xem trang Record of Changes và mục lục; `git diff --check`.

## 2026-12-06 — Report 7: chỉnh văn phong phần VI và VII theo phần I–IV

- [FA26SE115_Report7_Final.docx](deliverables/FA26SE115_Report7.docx) (và Google Doc cùng tên): bỏ các dòng "Source:", bỏ lệnh, đường dẫn, tên biến môi trường, mã commit và username GitHub; bảng biến môi trường ở VI.2.2 viết lại thành nhóm cấu hình bằng lời; thống nhất "Paper stage", "Run Package", "Release Manifest"; sửa tham chiếu trỏ tới mục không tồn tại (Chapter II section 8 thành Chapter VII section 3, Chapter V section 6 thành Chapter V section 5); bỏ các dòng Troubleshooting trùng bảng lỗi WF-01/WF-03 và câu "Running Environment" đứng lẻ. Không đổi số liệu, trạng thái mục tiêu, bảng đóng góp hay References.
- Đợt chỉnh tiếp theo (đã upload thành phiên bản mới trên Drive): đổi các đoạn chữ font Consolas ở VI–VII về Calibri như phần I–IV; mục VI.2.2 viết lại bước 1 và bước 5 cho cùng cách viết; VII.4 bỏ Minh Khánh (không phải thành viên) và thêm Trần Phú Thịnh vào danh sách tác giả gộp theo email; bảng Individual Contribution đổi tiêu đề cột và chỉnh lại độ rộng cột; bỏ mã OBJ-01…05 ở VII.1 và VII.2 (không khớp mã QO của phần II), cột Evidence chỉ còn trỏ tới Chapter V section 5 Test Reports; bỏ dòng OBJ trong bảng viết tắt; đổi 6 dòng trống sau bảng đang mang kiểu Heading 2 về dòng thường; xoá dòng "AI-use declaration" cuối phần VI.
- Không đổi BRD/PRD/Use Case Spec vì chỉ sửa văn phong.
- Validation: Codex viết lại, Claude duyệt từng đoạn; kiểm tra không còn mã máy bằng tìm mẫu; chuyển docx sang text bằng LibreOffice để đọc lại; `git diff --check`; xuất PDF bằng LibreOffice xem trang bảng đóng góp; kiểm tra XML hợp lệ sau mỗi lần sửa.

## 2026-12-06 — Vẽ lại Figure 18–25 và 31 theo code và Report 7, giữ style hình cũ

- Package ([Package-Diagram](diagrams/05-package/v2/Package-Diagram.png)): sửa trực tiếp file cũ, thêm runners, runner, connectors, đổi integrations thành authority, xếp lại tầng audit/access/configuration theo layering của code.
- ERD: [Conceptual-ERD](diagrams/06-database/Conceptual-ERD.png) dựa trên bản v3 cũ (Business-Detailed): đổi tên thực thể theo đúng 56 thực thể của mục IV.2.1 Report 7, xoá thực thể không có trong report cùng đường nối, thêm 18 thực thể còn thiếu (như Sign-in Code, Project Setting, Engine Command, Run Artifact, AI PI Consultation, Model Lease, Spending Alert, Audit Checkpoint) với quan hệ theo khoá ngoại trong code; giữ style cũ (hộp trắng Arial, crow's foot có nhãn động từ) và sắp xếp lại bố cục theo lưới cho gọn. [Database-Diagram](diagrams/06-database/Database-Diagram.png) giữ bố cục cũ, thêm 6 bảng có trong code nhưng còn thiếu (runners, runner_jobs, writing_document_versions, writing_bank_journals, writing_bank_contexts, dataset_column_classifications) cùng cột và khoá ngoại lấy từ model SQLAlchemy, nâng tổng số bảng lên 74. Đối chiếu ký hiệu crow's foot: đầu bảng cha vẽ bắt buộc khi FK NOT NULL, tuỳ chọn khi FK nullable (sửa 6 dây mới cho đúng); mọi FK trong code đều có dây. Vì hình ghi kiểu dữ liệu cụ thể (mức vật lý), caption Figure 23 trong Google Doc Report 7 đổi từ "Logical ERD" thành "Physical ERD".
- Class: trang Research Run và Research Engines trong [Class-Diagram-Authentication-Account.drawio](diagrams/07-class/v2/Class-Diagram-Authentication-Account.drawio) viết lại theo code; xuất [Research Run](diagrams/07-class/v2/Class-Diagram-Research-Run-Orchestration.png), [Research Engines](diagrams/07-class/v2/Class-Diagram-Research-Engines.png).
- Trang Research Run bỏ quan hệ PlatformAPI "manages" ResearchRun (đã thể hiện qua các thao tác trả về ResearchRun) để hình không còn đường cắt nhau. Logical ERD giữ bảng tenants vì hình vẽ theo database thật của code.
- Hai trang class mới vẽ theo đúng style các trang class còn lại (hộp kiểu Mermaid, font Trebuchet 16, stereotype chữ thường, ngăn trống cuối hộp, đường nối thẳng không bẻ góc, mũi tên giống các trang khác; PNG xuất -s 2 để không bị cắt); [build_class_diagrams.py](diagrams/07-class/v2/build_class_diagrams.py) đổi phần vẽ hộp và đường.
- Flowchart ([Research Pipeline](diagrams/15-flowchart/Flowchart-Research-Pipeline.png)): đổi nút kiểm tra giới hạn, tạo run và kiểm tra stage contract.
- Không đổi BRD/PRD/Use Case Spec vì chỉ đồng bộ hình với code và report.
- Report 7: [FA26SE115_Report7_Final.docx](deliverables/FA26SE115_Report7.docx) là bản mới nhất lấy từ Google Doc cùng tên, thay Figure 22 và 23 bằng hai ERD mới (giữ chiều rộng, chỉnh chiều cao theo tỉ lệ), gắn lại bookmark ở heading để mục lục bấm nhảy được tới mục (không đổi chữ các dòng còn lại); xoá khỏi mục lục 14 dòng trỏ tới heading không còn trong bài (Abstract, I.5.2 Quality Requirements Summary, I.6–I.10, II.7 Verification & Validation, Quality Management, II.8–II.11, III.10 AI Usage & Verification). Đã upload thành phiên bản mới của file trên Drive; xoá bản v11 ở deliverables/ và chuyển bản v11 trên Drive vào thùng rác.
- Validation: chạy builder, xuất PNG bằng draw.io CLI, xem từng hình; chuyển docx sang PDF bằng LibreOffice để kiểm tra file mở được; kiểm tra link mục lục trên Google Docs; `git diff --check`.

## 2026-12-06 — Report 7 bản v10 của leader: ghép phần V, TOC, hình và ba chỉnh sửa phần I

- Lấy bản v10 (leader đã làm xong I–IV) làm nền, ghép phần V của FA26SE115_Report7_No-Local-Node.docx (đã xoá), cập nhật TOC của V, thay Figure 7–9 bằng [WF-01](diagrams/14-business-flow/Business-Flow-WF-01.png), [WF-02](diagrams/14-business-flow/Business-Flow-WF-02.png), [WF-03](diagrams/14-business-flow/Business-Flow-WF-03.png), áp lại ba chỉnh sửa văn phong phần I. Thuật ngữ theo leader (Run Package, Release Manifest, Platform Admin, Approval); "Writing stage (writing)" ở VI rút còn "Writing stage". Kết quả: FA26SE115_Report7_Final_v11.docx (sau thay bằng [FA26SE115_Report7_Final.docx](deliverables/FA26SE115_Report7.docx)), đã upload thành file mới trong thư mục "1. Report" trên Drive. Trong deliverables/ bỏ FA26SE115_Report7_Final_v2.docx và FA26SE115_Report7_No-Local-Node.docx, chỉ giữ bản v11.
- Validation: xuất PDF bằng LibreOffice, chỉ có một phần V và VI nằm ngay sau; đã xem trang V và Figure 7.

## 2026-12-06 — Report 7 chính thức: chỉnh văn phong phần I

- FA26SE115_Report7_Final_v2.docx (đã xoá) thành bản Report 7 chính thức. Phần I chỉ sửa câu chữ, nội dung hệ thống giữ nguyên: bỏ vế "supporting documentation" ở câu dẫn mục 1 vì bảng không có dòng tài liệu; bỏ câu rào đón ở hạn chế của Julius AI (3.1.1); viết lại LI-10 cho thống nhất cách viết hoa và bỏ thuật ngữ "share grant". Không đổi BRD/PRD/Use Case Spec vì không đổi nghiệp vụ.
- Validation: đọc lại ba đoạn sau khi sửa; `git diff --check`.

## 2026-12-06 — Report 7 tổng bản v2: phần V, TOC và hình Business Flow

- Bản FA26SE115_Report7_Final_v2.docx (nội dung cuối của nhóm, trong Downloads) được thay phần V bằng phần V của FA26SE115_Report7_No-Local-Node.docx (đã xoá); TOC đổi mục con của V, số trang từ VI trở đi lùi 16; Figure 7, 8, 9 thay bằng [WF-01](diagrams/14-business-flow/Business-Flow-WF-01.png), [WF-02](diagrams/14-business-flow/Business-Flow-WF-02.png), [WF-03](diagrams/14-business-flow/Business-Flow-WF-03.png). Phần khác giữ nguyên; người dùng tự upload.
- Validation: xuất PDF bằng LibreOffice, xem trang hình và TOC.

## 2026-12-06 — Vẽ lại Business Flow WF-01, WF-02, WF-03 theo nội dung mới của Report 7 tổng (III.4.1)

- [build_business_flows.py](diagrams/14-business-flow/build_business_flows.py): WF-01 thêm kiểm tra quyền, dataset, giới hạn run và ngân sách, khóa protocol khi cần kiểm định xác nhận, Reviewer duyệt độc lập, kết thúc ở Research Package; WF-02 thêm điều kiện Autopilot, ghi nhận quyết định và deviation; WF-03 theo Run Package, Release Manifest, Approval khớp phiên bản và Share Grant. Bỏ tên mã máy và số BR trên hình. Hình thoi có nhãn dài to hơn. Overall giữ nguyên.
- Regenerate [WF-01](diagrams/14-business-flow/Business-Flow-WF-01.png), [WF-02](diagrams/14-business-flow/Business-Flow-WF-02.png), [WF-03](diagrams/14-business-flow/Business-Flow-WF-03.png) bằng draw.io CLI; nội dung Report 3 (BRD/PRD/UC Spec) không đổi vì text đã được nhóm sửa.
- Validation: xuất PNG, xem từng hình; `git diff --check`.

## 2026-12-06 — Report 7 tổng trên Drive: thay phần V và TOC

- Bản Drive của FA26SE115_Report7_Final.docx (gồm chỉnh sửa của leader lúc 02:18) được thay phần V bằng phần V của FA26SE115_Report7_No-Local-Node.docx (đã xoá) (Scope, Strategy, Plan, Test Cases, Test Reports theo hai file Report 5 mới); TOC đổi mục con của V, số trang từ VI trở đi lùi 16. Các phần khác giữ nguyên. Upload dạng phiên bản mới trên Drive.
- Validation: xuất PDF bằng LibreOffice, xem trang phần V và TOC.

## 2026-12-06 — Report 7 (No-Local-Node) phần V theo hai file test mới

- FA26SE115_Report7_No-Local-Node.docx (đã xoá) mục V.4, V.5: tên file đổi thành [Report5_Unit Test.xlsx](deliverables/Report5_Unit%20Test.xlsx) và [Report5_Test Report.xlsx](deliverables/Report5_Test%20Report.xlsx), link Drive trỏ bản mới; bốn hình thay bằng sheet Function List, Unit Test Report, Test Case List, Test Statistics của hai file. V.3.3: Unit Test kết thúc 12/06/2026, kiểm thử hệ thống kết thúc 12/05/2026 theo Record of change.
- [Report5_Test Report.xlsx](deliverables/Report5_Test%20Report.xlsx): sheet "Dossier and Approval" đổi thành "Run Package and Release" (builder [build_report5_test_report.py](deliverables/tests/build_report5_test_report.py)), build lại từ RUN-01, RUN-04, RUN-05, lưu qua LibreOffice; so với bản trước chỉ khác tên sheet và công thức tham chiếu. Hình Test Statistics trong Report 7 chụp lại.
- Report 7 V.2.3: bỏ dòng Vitest (file Unit Test chỉ gồm back end và AI engine). V.3.1: Trần Phú Thịnh viết system test.
- [Report 5 Test Cases](deliverables/reports-v2/FA26SE115_Report5_Test_Cases.xlsx): F-13 đổi tên thành "Run Package and Release Management" (sheet Commitment, Test Cases).
- Không đổi BRD/PRD/Use Case Spec.
- Validation: xuất PDF bằng LibreOffice, xem trang 376–381; `git diff --check`.

## 2026-12-06 — Report 7 (No-Local-Node) viết lại Part I, II theo bố cục mẫu FI2M

- FA26SE115_Report7_No-Local-Node.docx (đã xoá): Part I, II viết ngắn gọn cho hội đồng, bỏ tên mã máy (DatasetSnapshot, AnalysisPlan, EvidenceBundle, PaperPack). Bố cục theo [mẫu tham khảo](docs/example/) (bảng Quality 6 cột, Risks có Response Plans, Training theo Training Area / Participants / When, Duration / Waiver Criteria). Part III–VI giữ nguyên.
- Đối chiếu hệ thống (logos 854a7c87): bỏ "Research Dossier", thay bằng run package và Release manifest; giới hạn run theo người dùng và toàn Platform; Paper stage (writing); Python 3.12, PostgreSQL 16, hạ tầng VPS/Docker/Dokploy/Cloudflare/R2. Effort thống nhất 173 man-days theo WBS; bỏ cụm "pull requests reviewed".
- Báo cáo rà soát: [review-261206-0156-r7-no-local-node-part-i-ii.md](plans/reports/review-261206-0156-r7-no-local-node-part-i-ii.md). Không đổi BRD/PRD/Use Case Spec: chỉ sửa cách trình bày và số liệu kế hoạch.
- Validation: xuất PDF bằng LibreOffice, xem trang Part I–II (bảng, hình Scrum, chú thích); `git diff --check`.

## 2026-12-06 — Report 5 điền vào template Test Report và Unit Test của trường (logos 295426c3, unit test trên 854a7c87)

- [Report5_Test Report.xlsx](deliverables/Report5_Test%20Report.xlsx): 113 case API của [Report 5 Test Cases](deliverables/reports-v2/FA26SE115_Report5_Test_Cases.xlsx), 18 sheet (15 feature, vòng đời Project, vòng đời Research Run, NFR); Round 1 = RUN-01 (608ec628, 110/113), Round 2 = RUN-04 (cb52c1ce, 113/113), Round 3 = RUN-05 mới trên 295426c3 (113/113). Builder [build_report5_test_report.py](deliverables/tests/build_report5_test_report.py), run [run-05-295426c3.json](deliverables/tests/runs/run-05-295426c3.json).
- [Report5_Unit Test.xlsx](deliverables/Report5_Unit%20Test.xlsx) (template .xls chuyển sang xlsx): 64 function, 712 UTCID; back end 40 function management (316 UTCID) và AI engine 24 function (396 UTCID: stage dataset, hypothesis, experiment-design, execution, writing; oversight; package engine, analysis, discovery, recompute, tables; runner). Ma trận Condition/Confirm lấy từ chính test (vai trò người gọi, HTTP status, mã lỗi, exception, setup model/dữ liệu), tham khảo mẫu FI2M; 712/712 pass. Builder [build_unit_test.py](deliverables/tests/build_unit_test.py), spec [unit_spec.py](deliverables/tests/unit_spec.py) và [stage_spec.py](deliverables/tests/stage_spec.py), JUnit [unit-run-854a7c87/](deliverables/tests/unit-run-854a7c87/).
- Lần chạy đầu trên 295426c3 có 22 test fail ở AI engine (16 UTCID). Đã sửa trong logos, nhánh fix/unit-test-failures, merge vào dev là 854a7c87: stub dataset ghi giả định một lần mỗi câu hỏi như engine; contract xuất ErpSection/ErpSectionRef; tables so số thực với sai số 1e-12 (BLAS Apple Silicon); test execution theo luật adjustment_flips hạ claim xuống exploratory; engine hỏi lại câu hỏi của researcher khi run bị pause trước lúc trả lời (lỗi thật: pause ở bước chọn giả thuyết làm mất câu hỏi), test hypothesis hỏi rõ bước chọn. 4 test writing chỉ timeout khi máy quá tải. Chạy lại toàn bộ suite trên 854a7c87, từng project một: 5664 test, 0 fail, 11 skip; Unit Test 712/712, successful coverage 100%.
- Cover "Record of change" của hai file ghi đủ các bản đã build trước đó (lấy từ git history: 10/30 trên af201866, 11/27 trên 9e65ea8a, 12/04 template v2 trên cb52c1ce); mọi ngày (Cover, Statistics, ngày test) ghi dạng text mm/dd/yyyy, cột mô tả bỏ định dạng ngày của template (viewer hiện thành "$"). Hai file lưu lại qua LibreOffice để Office Viewer mở được. Link sheet theo mẫu FI2M: chỉ cột Sheet Name (Functions, Statistics của Unit Test; Test Cases của Test Report) là link nội bộ, chữ xanh gạch chân; các cột khác chữ đen.
- Câu chữ 113 case viết lại theo giọng mẫu FI2M (Codex viết, Claude kiểm tra theo quy tắc: description "Verify that ...", các bước đánh số là câu đầy đủ có dữ liệu cụ thể, Expected là câu hoàn chỉnh, mã lỗi trong ngoặc tròn, không mất endpoint hay mã lỗi nào), lưu ở [case_wording.json](deliverables/tests/case_wording.json). Màu chữ theo mẫu: nội dung đen, không nghiêng; bỏ kiểu xanh lá nghiêng của template; nhãn header nâu đậm; chỉ link sheet xanh gạch chân.
- Template gốc lưu ở [deliverables/tests/templates/](deliverables/tests/templates/). Không đổi BRD/PRD/Use Case Spec: chỉ điền kết quả test.
- Validation: LibreOffice tính lại công thức hai file (Test coverage 100%, Successful 100%); `git diff --check`.

## 2026-12-05 — Font và cỡ chữ Report 1–7 theo template GVHD

- [Report 1](deliverables/reports-v2/FA26SE115_Report1.docx)–[Report 6](deliverables/reports-v2/FA26SE115_Report6.docx), [Report 7 tổng](deliverables/reports-v2/FA26SE115_Report7_Final.docx): thân bài và bảng Calibri 11 (bảng trước là 10), Heading 1/2/3/4 Calibri Light 16/13/12/12 như [template v2](docs/required/SEP490_Report7_Final_Project_Report_v2.docx); font mặc định file Calibri 11 thay Arial 10.5.
- Report 7: Acknowledgement theo bản nhóm viết lại (in đậm tên giảng viên, hội đồng và trường; "will continue to inform").
- Không đổi nội dung nghiệp vụ; BRD/PRD/Use Case Spec giữ nguyên.
- Validation: build lại docx + PDF (R3 214 trang, R7 373 trang); kiểm tra font/cỡ chữ từng run; audit R7 sạch; `git diff --check`.

## 2026-12-05 — Report 1–7 viết lại cho hội đồng, đối chiếu Guideline GVHD

- Văn phong: bỏ kiểu ghi chú markdown (bullet "Nhãn: nhiều câu", URL trần), thêm câu dẫn trước bảng, tiêu đề phụ in đậm; [Report 2](deliverables/reports-v2/FA26SE115_Report2.docx) §9 theo bản viết lại của leader.
- [Report 7 tổng](deliverables/reports-v2/FA26SE115_Report7_Final.docx): bỏ chương IV Research Component, đánh lại số chương (SDD IV, Testing V, Release VI, Conclusion VII); Abstract viết lại cho hội đồng, không liệt kê công nghệ; trạng thái OBJ theo Achieved/Partially/Not achieved; Acceptance Record ghi Not applicable.
- [Report 3](deliverables/reports-v2/FA26SE115_Report3.docx) §4.2: đặc tả đủ 57 use case UC-01..UC-57; thêm actor AI Engine; sửa truy vết FR-27, FR-214, FR-232.
- [Report 1](deliverables/reports-v2/FA26SE115_Report1.docx) §7 và Report 2 §10: chỉ liệt kê sản phẩm bàn giao thật theo Guideline; bỏ Open Items.
- [Report 5](deliverables/reports-v2/FA26SE115_Report5.docx): ghi rõ ngưỡng chưa đạt, NFR "Pass on the measured sample", tỷ lệ bao phủ BR/transition/FR Must. [Report 4](deliverables/reports-v2/FA26SE115_Report4.docx), [Report 6](deliverables/reports-v2/FA26SE115_Report6.docx): thuật ngữ, bảng lỗi.
- Không đổi BRD/PRD/Use Case Spec về nghiệp vụ; chỉ sửa trình bày, truy vết và đặc tả UC từ nội dung có sẵn.
- Validation: build lại docx + PDF; audit R7 (hình 1–41, 0 em dash/`TBD`); xem ảnh trang PDF; `git diff --check`.

## 2026-12-05 — Link hình tới Drive, Use Case và bảng test theo template v2

- Chú thích "Figure N." trong [Report 7 tổng](deliverables/reports-v2/FA26SE115_Report7_Final.docx) (31 hình) và [Report 1](deliverables/reports-v2/FA26SE115_Report1.docx), [Report 2](deliverables/reports-v2/FA26SE115_Report2.docx), [Report 3](deliverables/reports-v2/FA26SE115_Report3.docx), [Report 4](deliverables/reports-v2/FA26SE115_Report4.docx) gắn hyperlink tới đúng file sơ đồ trên Drive.
- [Report 3](deliverables/reports-v2/FA26SE115_Report3.docx) §4.2: 29 use case lõi viết dạng bảng Field | Content theo template v2.
- [Report 5](deliverables/reports-v2/FA26SE115_Report5.docx): thêm bảng test case tiêu biểu và bảng tổng hợp theo Level/Feature (113 case, RUN-04).
- Ảnh giới hạn cả chiều rộng và chiều cao, giữ cùng trang với chú thích; Report 7 tổng còn 286 trang. PDF trong [pdf/](deliverables/reports-v2/pdf/).
- Nguồn sơ đồ cập nhật trong [diagrams/](diagrams/) (business flow, screen flow, class, context, system overview, ERD, use case, sequence, [15-flowchart](diagrams/no-local-node/15-flowchart/)).
- Không đổi BRD/PRD/Use Case Spec: chỉ đổi cách trình bày, không đổi nghiệp vụ.
- Validation: build lại docx + PDF; audit Report 7 (hình đánh số 1–41, không còn bảng dính nhau, không em dash/`TBD`); xem ảnh trang PDF; đối chiếu 31 link với ID file trên Drive; `git diff --check`.

## 2026-12-05 — Report 1–7 hoàn thiện: test chạy lại trên cb52c1ce, abstract mới

- [Report 5](deliverables/reports-v2/FA26SE115_Report5.docx) và workbook [Test Cases](deliverables/reports-v2/FA26SE115_Report5_Test_Cases.xlsx): chỉ báo cáo 113 case Pass; thêm RUN-04 trên logos `cb52c1ce` (113/113 Pass, [run record](deliverables/tests/runs/run-04-cb52c1ce.json)), số NFR mới (TC-050 p95 0.199 s); thêm 1,168 unit test, coverage 62% ([JUnit](deliverables/tests/unit-run-cb52c1ce/)).
- [Report 6](deliverables/reports-v2/FA26SE115_Report6.docx): cấu hình máy chủ thật, phiên bản production `ec5ebfdd`/`43de0a2`, bộ test chạy trên `cb52c1ce`; tài khoản demo, quy trình reset.
- [Report 1](deliverables/reports-v2/FA26SE115_Report1.docx)/[Report 2](deliverables/reports-v2/FA26SE115_Report2.docx): lead WP mới, nhãn phần việc, RACI, MSSV trên bìa.
- [Report 7 tổng](deliverables/reports-v2/FA26SE115_Report7_Final.docx): viết lại Abstract; bỏ mọi câu kiểu "next review"/kế hoạch cập nhật, phần chưa đo ghi là phạm vi và phương pháp đánh giá; bìa gọn lại; bullet đồng bộ; PDF cả 7 report trong [pdf/](deliverables/reports-v2/pdf/).
- Không đổi BRD/PRD/Use Case Spec: chỉ cập nhật kết quả test, thông tin triển khai và cách trình bày.
- Validation: API runner 113/113 Pass trên `cb52c1ce`; unit test 1,168 Pass; build lại docx + PDF, grep PDF không còn `TBD`, `next review`, số đo cũ; audit định dạng (lề, cỡ chữ, font, bullet) đồng nhất 7 report; `git diff --check`.

## 2026-12-04 — Sơ đồ Report 2 và script test case v2 của Report 5

- Thư mục [diagrams/no-local-node/13-management/](diagrams/no-local-node/13-management/): builder và file `.drawio`/`.png` của Iteration Gantt và Verification Flow, dùng trong [Report 2](deliverables/reports-v2/FA26SE115_Report2.docx).
- [run_test_cases_v2.py](deliverables/tests/run_test_cases_v2.py): runner TC-001..042 của workbook Test Cases v2, gọi API thật trên stack local; [build_test_cases_v2.py](deliverables/tests/build_test_cases_v2.py) điền workbook v2 từ các lần chạy. Phần test còn dở (khoảng 85 case), chờ leader đẩy code mới rồi chạy lại.
- Không đổi BRD/PRD/Use Case Spec: chỉ thêm nguồn sơ đồ và công cụ test.
- Validation: kiểm tra không có secret trong script; `git diff --check`.

## 2026-12-04 — Business flow Report 3 vẽ lại theo Guideline của GVHD

- Thư mục mới [diagrams/no-local-node/14-business-flow/](diagrams/no-local-node/14-business-flow/): builder [build_business_flows.py](diagrams/no-local-node/14-business-flow/build_business_flows.py) sinh 4 activity diagram swimlane dạng `.drawio` (Overall, WF-01, WF-02, WF-03); file `.png` xuất từ draw.io CLI.
- Theo Report 3 Guideline 4.1 ("gắn mã BR tại mọi điểm rẽ, vẽ cả nhánh ngoại lệ quan trọng") và ví dụ `Total at least 50M? BR-02`:
  - Mỗi điểm rẽ mang đúng một BR, viết không có ngoặc.
  - Nút hành động bỏ mã BR, trừ khi bước đó chỉ áp dụng một quy tắc (`Lock the AnalysisPlan, BR-44`).
  - Bước kiểm tra gộp ở Overall tách thành `Has access? BR-02`, `Active run? BR-09`, `Budget left? BR-56`, mỗi điểm rẽ có nhánh từ chối.
- Mã BR bỏ khỏi nhãn hình vẫn có trong phần mô tả và Flow steps dưới mỗi hình. Flow steps của Overall đổi theo ba điểm rẽ mới.
- Build lại [Report 3](deliverables/reports-v2/FA26SE115_Report3.docx) (150 trang) và [Report 7 tổng](deliverables/reports-v2/FA26SE115_Report7_Final.docx) (322 trang, 39 hình).
- Không đổi BRD/PRD/Use Case Spec: chỉ đổi cách vẽ, không đổi nghiệp vụ.
- Validation: chạy builder, xuất PNG và xem lại cả 4 ảnh (không chồng nét, nhãn BR không bị cắt dòng); mỗi docx build hai lần để điền số trang mục lục; `git diff --check`.

## 2026-12-03 — Report 1–6 và Report 7 tổng theo template v2 của GVHD

- Thư mục mới [deliverables/reports-v2/](deliverables/reports-v2/): bảy file docx viết theo template v2 và Guideline trong [docs/required/](docs/required/). Định dạng, trang bìa và mục lục lấy từ [Report 7 không Local Node](deliverables/FA26SE115_Report7_No-Local-Node.docx).
  - [Report 1](deliverables/reports-v2/FA26SE115_Report1.docx) Project Introduction, [Report 2](deliverables/reports-v2/FA26SE115_Report2.docx) Project Management Plan, [Report 3](deliverables/reports-v2/FA26SE115_Report3.docx) SRS (168 trang), [Report 4](deliverables/reports-v2/FA26SE115_Report4.docx) SDD (70 trang), [Report 5](deliverables/reports-v2/FA26SE115_Report5.docx) Test Documentation (31 trang).
  - [Report 6](deliverables/reports-v2/FA26SE115_Report6.docx) Software User Guides (25 trang): cài đặt lấy từ README, compose và `.env.example` của repo `logos` (commit `94eb2492`) và frontend (`43de0a2`); 10 ảnh màn hình WF-01..03 lấy từ phần III của Report 7 cũ; Troubleshooting lấy từ lỗi thật khi dựng stack local ngày 2026-12-03.
  - [Report 7 tổng](deliverables/reports-v2/FA26SE115_Report7_Final.docx) (322 trang): ghép R1–R6 theo thứ tự chương của template, bỏ Record of Changes từng report, đánh lại 39 hình, đổi tham chiếu "Report N" thành "Chapter …". Chương IV Research Component ghi Not applicable theo quyết định của leader. Thêm Abstract, Definition and Acronyms, VIII Conclusion (OBJ-01..05, Limitations, AI Usage, Individual Contribution lấy bằng `git shortlog` và `gh` ngày 2026-12-03, Acceptance Record Not applicable) và References.
- Bản cũ [Report 7](deliverables/FA26SE115_Report7.docx) và [Report 7 không Local Node](deliverables/FA26SE115_Report7_No-Local-Node.docx) giữ nguyên.
- Không đổi BRD/PRD/Use Case Spec: nội dung được tái cấu trúc từ tài liệu hiện có và code, không thay đổi nghiệp vụ.
- Còn mở: 32 chỗ `[TBD]` trong Report 7 tổng (số defect, đo NFR, kết quả đo OBJ, tag release, tài khoản demo, cấu hình máy chủ).
- Validation: mỗi docx build hai lần để điền số trang mục lục từ bản PDF xuất bằng LibreOffice; xem lại bằng ảnh trang bìa, trang có ảnh workflow và trang VIII; `git diff --check`.

## 2026-11-27 — Report 5 Unit Test và Test Report làm lại theo code hiện tại (Report 7 Part V)

- Nguồn: repo BE `logos` commit `9e65ea8a`; lần trước dùng `af201866`, cách 1468 commit. Spec cũ chỉ còn 112/330 tên test khớp, 4 file nguồn đã mất, route integrations của project đã gỡ.
- Unit Test: [unit_spec.py](deliverables/tests/unit_spec.py) viết lại từ `services/management/tests`. Có 41 hàm nguồn (route handler hoặc hàm nghiệp vụ, kèm dòng code) và 325 UTCID, mỗi UTCID là một pytest test của module tương ứng; cờ `local_node` đánh dấu `create_runner`. Bỏ `unit_spec_more.py`. [build_unit_test.py](deliverables/tests/build_unit_test.py) đổi theo: một case mang file test riêng, ENV theo commit mới, thêm cờ `--no-local-node`.
  - Kết quả từ JUnit của lần chạy thật: `uv run --package management pytest -m "not live and not bench and not db"`, 587 passed, 8 deselected, 0 failed (pytest 8.4.2, Python 3.12.13). Một test chỉ chạy trên PostgreSQL (marker `db`) không được đưa vào spec.
  - Output: [FA26SE115_Report5_Unit Test.xlsx](deliverables/FA26SE115_Report5_Unit%20Test.xlsx) (41 hàm, 325 case, N/A/B = 111/176/38, tất cả Passed) và [bản không Local Node](deliverables/FA26SE115_Report5_Unit%20Test_No-Local-Node.xlsx) (40 hàm, 316 case).
- System test: [run_system_test.py](deliverables/tests/run_system_test.py) cập nhật theo API hiện tại.
  - Bỏ 2 case webhook integration vì route không còn. Thêm case rename connection, preview qua connection, upload/download project file, file sai định dạng, global search, `/users` bị chặn với user thường và log monitoring của admin.
  - ST-RUN-02 đổi theo hành vi mới: hệ thống kiểm tra engine trước model, nên trả 503 `ENGINE_UNAVAILABLE`.
  - Chạy trên docker compose dev, chỉ `db` và `management`. Override không nạp `.env.local`, nên không gửi email thật và không dùng R2; private host được cho phép.
  - 3 round ngày 2026-11-27, 63 case. Round 1: 2 Failed, đều do script test (body preview sai schema, ST-RUN-02 mong 409 cũ); sửa script rồi chạy lại. Round 2 và 3: 54 Passed, 0 Failed, 9 Pending; Pending là các case run cần engine và LLM key.
  - Builder [build_test_report.py](deliverables/tests/build_test_report.py) lấy mô tả case từ round mới nhất, ENV/REQ theo stack mới, thêm cờ `--no-local-node`. Output: [FA26SE115_Report5_Test Report.xlsx](deliverables/FA26SE115_Report5_Test%20Report.xlsx) (8 feature, 63 case) và [bản không Local Node](deliverables/FA26SE115_Report5_Test%20Report_No-Local-Node.xlsx) (7 feature, 59 case). Xoá các file `round*-aborted*.json` cũ.
- [Report 7](deliverables/FA26SE115_Report7.docx) và [Report 7 không Local Node](deliverables/FA26SE115_Report7_No-Local-Node.docx) Part V 3.3 Test Milestones: điền ngày. Unit Test 10/18/2026–11/27/2026, tính từ commit test đầu tiên; IT/ST 10/30/2026–11/27/2026. Bảng công cụ và môi trường đã khớp nên giữ nguyên: pytest 8.4.2, Vitest 5.0.3, Docker 29.1, Python 3.12, PostgreSQL 16.
- Google Sheets online (Unit Test, Test Report) đã được thay bằng File → Import → Replace spreadsheet, ID giữ nguyên; gid tab mới: Unit Test Functions 1007217211, Statistics 470349556; Test Report Test Cases 1409681488, Test Statistics 1877830193.
- Hai Google Doc (FA26SE115_Report7_supplement và FA26SE115_Report7_No-Local-Node): điền ngày bảng 3.3 Test Milestones; link 4.1/5.1 trỏ tab Functions/Statistics của Unit Test, 4.2/5.2 trỏ tab Test Cases/Test Statistics của Test Report. Đã kiểm tra bằng bản export HTML của từng Doc.
- Không đổi BRD/PRD/Use Case Spec: chỉ làm lại tài liệu kiểm thử theo code.
- Validation: pytest JUnit 587/587 passed; system test round 2–3 không có case Failed; LibreOffice tính lại công thức. Test Statistics: 54/0/9/63, coverage 85.7%. Unit Statistics: 325 Passed, coverage 100%. `git diff --check`.

## 2026-11-27 — Report 7 Part IV 2: Database Diagram theo database thật

- Nguồn: repo BE `logos` (commit `9e65ea8a`), chạy `alembic upgrade head` (102 migration) trên Postgres 16 tạm, xuất `pg_attribute`/`pg_constraint` schema `public`: 70 bảng, 86 khoá ngoại. Dump lưu tại [db-columns.txt](diagrams/06-database/db-columns.txt), [db-keys.txt](diagrams/06-database/db-keys.txt). Đọc thẳng database vì 6 bảng `config_versions`, `config_snapshots`, `approval_*`, `authority_receipts` có trong migration nhưng không nằm trong model registry.
- [build_db_diagram.py](diagrams/06-database/build_db_diagram.py): bố cục 6 cột theo nhóm nghiệp vụ cho 70 bảng; bỏ 6 bảng cũ không còn (`platform_settings`, `engine_settings`, `project_settings`, `project_integrations`, `integration_deliveries`, `research_bundle_seals`); bỏ nhãn tiêu đề ở góc trên trái; bảng có trong bố cục nhưng không có trong dump được bỏ qua để dùng chung cho bản không Local Node.
- Bản chính: [Database-Diagram.drawio](diagrams/06-database/Database-Diagram.drawio), PNG, SVG xuất lại.
- Bản không Local Node: [dump đã lọc](diagrams/no-local-node/06-database/db-columns.txt) bỏ `runners`, `runner_jobs`, cột `dataset_versions.runner_id` và FK liên quan (68 bảng, 81 khoá ngoại); [drawio](diagrams/no-local-node/06-database/Database-Diagram.drawio) và PNG xuất lại.
- [Report 7](deliverables/FA26SE115_Report7.docx) và [Report 7 không Local Node](deliverables/FA26SE115_Report7_No-Local-Node.docx): thay ảnh Figure IV-5 (`media/image324.png`), khung ảnh chỉnh theo tỉ lệ mới, rộng giữ nguyên. Chữ mục 2.1/2.2 (Entities, Table Details) không đổi.
- Bản online có Local Node: Drive thư mục "Diagram OpenAI-Scientist" tải phiên bản mới cho `Database-Diagram.png` và `Database-Diagram.drawio.png` (link giữ nguyên); Google Doc FA26SE115_Report7_supplement thay ảnh Figure IV-5 và reset khung cắt cũ.
- Bản online không Local Node: Drive thư mục "Diagram OpenAI-Scientist No-Local-Node" tải phiên bản mới cho `Database-Diagram.png` (link giữ nguyên); Google Doc FA26SE115_Report7_No-Local-Node thay ảnh Figure IV-5 và reset khung cắt cũ.
- Không đổi BRD/PRD/Use Case Spec: chỉ cập nhật hình database theo code.
- Validation: builder chạy không lỗi (route xong toàn bộ FK); xem lại PNG; docx `testzip` sạch, ảnh chỉ được tham chiếu một lần; `git diff --check`.

## 2026-11-25 — Report 7 bản không có Local Node

- Tài liệu mới FA26SE115_Report7_No-Local-Node.docx (đã xoá), chép từ [Report 7](deliverables/FA26SE115_Report7.docx): nhóm bỏ Local Node, dữ liệu chỉ lưu và xử lý trên Platform. Bản chính giữ nguyên.
  - Part I–II: bỏ FE-12, LI-09, WBS 3.3/3.4 (tổng 171 → 163, kèm dự phòng 181 → 173), rủi ro số 10 (đánh lại 10–13), UC 24–26 (đánh lại số thứ tự), câu Local Node trong phần tổng quan, kiểm thử, đào tạo và bàn giao.
  - Part III: bỏ mục 3.8 Local Node; FR-249/250 chuyển vào 3.3.11 General Rules. FR-121/125/127, BR-18 viết lại theo dữ liệu trên Platform; bỏ BR-19/20/21/80, NFR-13/19/29, MSG-15–22, SC-30, interface Local Node; Decision Inbox còn bảy loại mục (bỏ release review); bỏ tham chiếu FR-231–248, FR-251–253.
  - Part IV: bỏ TB-04, QS-06/07, ADR-10, R-02, R-09, quality goal Data privacy, sequence 3.3.11–3.3.13 và State Diagram Local Node; sáu building block, sáu image (bỏ capstone-runner); bỏ ReleasePolicy/ReleaseReview.
  - Part VI: bỏ yêu cầu máy Local Node, hướng dẫn ghép nối, mục 3.3.10, trạng thái node_offline và nhóm MSG Local Node.
  - Ảnh thay mới: Context, Use Case, 5 Screen Flow, IV-1, IV-2, IV-3, IV-5; bỏ 7 ảnh không còn dùng.
- Đánh lại mã liền mạch trong bản không Local Node (1052 chỗ, kể cả tham chiếu): FE 1–15, LI 1–20, BR 1–97, FR 1–232 (theo thứ tự xuất hiện; FR-249/250 cũ thành FR-145/146), NFR 1–47, MSG 1–53, UC 1–46, TB 1–4, QS 1–13, ADR 1–15, R 1–10. Lấp luôn khoảng trống có sẵn ở FE-16, LI-17/18, UC-37 của bản chính. Mã nằm trong ảnh UI/diagram không đổi.
- Diagram: [diagrams/no-local-node/](diagrams/no-local-node/README.md) chứa bản sao đã bỏ Local Node (context, use case, screen flow, architecture, AI tier, deployment, package, database, class, sequence Data Management). Diagram gốc không đổi.
- Drive và Google Doc: tải 103 PNG lên thư mục Drive riêng của bản không Local Node (cấu trúc như Drive bản chính; không tải State 03 Local Node, `Database-Diagram.drawio.png`, bản Screen Flow No-Labels-BW). Sửa trực tiếp 98 link chú thích hình trong Google Doc sang file trên Drive mới; kiểm tra lại bằng bản mobilebasic: 98 chú thích, 98 ID duy nhất, khớp toàn bộ danh sách ID mới, không còn link Drive bản chính.
- Không đổi BRD/PRD/Use Case Spec của bản chính: thay đổi chỉ nằm trong bản báo cáo tách riêng.
- Validation: quét toàn văn docx không còn "Local Node", "local data", "Release Gate", "release review/log", "probe budget", FE-12, SC-30, MSG-15–22; docx render PDF bằng LibreOffice (401 trang), xem lại trang 39, 41, 186, 229; `pdftotext` không còn "Local Node"; `git diff --check`.

## 2026-11-24 — Report 7 Part IV: package, class và sequence diagram

- Package: [build_package_diagram.py](diagrams/05-package/v2/build_package_diagram.py) bỏ tiền tố `logos_` khỏi tên package, khung đổi thành "pkg OpenAI-Scientist"; xuất lại [draw.io](diagrams/05-package/v2/Package-Diagram.drawio) và [PNG](diagrams/05-package/v2/Package-Diagram.png).
- Class: [class_model.py](diagrams/07-class/v2/class_model.py) theo entity của Database Design, thêm ScientificCore, ApprovalService, IdentityService; bỏ vài quan hệ trùng (IdentityService→Tenant, ConfigVersion→PolicyRule, ProjectService→BudgetAccount), quan hệ binds credential chuyển sang SecretService. [draw.io](diagrams/07-class/v2/Class-Diagram-Authentication-Account.drawio) giữ bố cục v1; 8 trang được rà lại điểm nối, đường vuông góc, nhãn không đè đường và không đè nhau. Xuất lại 8 PNG `Class-Diagram-*.png` ở scale lớn nhất không bị cắt (so chiều cao nét vẽ với bản scale 1, vì draw.io cắt ảnh lớn nhưng vẫn để nền trắng); [Class-Diagrams-Mermaid.md](diagrams/07-class/v2/Class-Diagrams-Mermaid.md) sinh lại.
- Sequence: `heartbeat(nodeId)` đổi thành `checkHealth(nodeId)` trong [sequence_flows.py](diagrams/08-sequence/sequence_flows.py) và [Data Management drawio](diagrams/08-sequence/03-data-management/Sequence-Diagrams-Data-Management.drawio); toàn bộ PNG sequence xuất lại cỡ lớn, cùng style.
- Sequence khớp class diagram và docs: [sequence_flows.py](diagrams/08-sequence/sequence_flows.py), [build_sequence_groups.py](diagrams/08-sequence/build_sequence_groups.py).
  - Actor nhóm Admin theo Part III 3.9: Tenant Admin, còn Platform Operator dùng cho audit log, health, benchmark và overview; bỏ "Platform Admin". Kiểm tra quyền dùng `requireTenantAdmin(userId)` hoặc `requireRole(user, platform, action)`, bỏ `requirePlatformAdmin` (không có trong class diagram).
  - Connection gọi `SourceConnector` thay vì entity `Connector`; Cancel and Synchronize Run chỉ dùng hàm đã có (`syncRun`, `submit`, `cancel`, `onRunEvent`, `recordUsage`); Grant or Revoke Tenant Admin đi qua `grantTenantAdmin`/`revokeTenantAdmin` → `requestRoleChange` → `vote` → `applyReceipt`.
  - Sinh lại drawio nhóm 3, 4, 8 (cả [v2/08](diagrams/08-sequence/v2/08-administration-monitoring/Sequence-Diagrams-Administration-Monitoring.drawio)).
  - Sửa lỗi xuất ảnh lệch một tab (PNG mang nội dung tab kế tiếp); 87 PNG sequence xuất lại, đối chiếu tên tab với tên file.
- [Report 7](deliverables/FA26SE115_Report7.docx): ảnh class, sequence và package thay bằng bản mới, rộng 17,1 cm; media cũ giữ nguyên.
- [Report 7](deliverables/FA26SE115_Report7.docx) Part V (Test Plan): sửa văn phong bảng chiến lược kiểm thử (Objective của 4 mức test, thời điểm "On the local Docker stack, before release", người thực hiện "All members", tiêu chí hoàn thành "Every case passed, or pending with a reason", công cụ "Python API test script", phiên bản N/A cho script và GitHub Actions). Mục 3.3 Test Milestones còn trống ngày, chờ nhóm cung cấp.
- Link hình Report 7: cập nhật link Drive của Figure 1.1 (System Context) và Figure IV-3.8.9 (Grant or Revoke Tenant Admin) theo bản Google Docs đã sửa; 102 link chú thích hình khớp bản Google Docs.
- Google Drive: 87 PNG sequence, 8 PNG class và PNG package được tải lên dạng phiên bản mới của file cũ để giữ nguyên link; không tải file drawio.
- Google Docs: tải lên bản docx nén ảnh (tối đa 2000 px, 256 màu) để dưới giới hạn nhập ~50 MB; bản nén không commit, docx gốc giữ ảnh đầy đủ.
- Report 7 docx: bỏ 330 ảnh cũ không còn được tham chiếu (ẩn, không hiển thị) để file dưới giới hạn 100 MB của GitHub (139 MB → 63 MB); 212 ảnh hiển thị giữ nguyên từng byte.
- Report 7 docx lấy bản nén ảnh làm bản gốc (ảnh tối đa 2000 px, 256 màu): 63 MB → 19 MB, đủ 212 ảnh, khớp bản đang dùng trên Google Docs.
- Validation Google Docs: tải bản export docx, đối chiếu 102/102 link chú thích hình với docx gốc, 214/214 ảnh nhúng.
- Không đổi BRD/PRD/Use Case Spec: chỉ là ảnh thiết kế, requirement không đổi.
- Validation: kiểm tra từng PNG không bị cắt (dòng/cột mực cuối cách mép); verify hình học class diagram (không đường xuyên hộp); docx render PDF bằng LibreOffice (419 trang), xem lại trang 253, 296, 316 và 387; script đối chiếu mọi lời gọi hàm trong sequence với class diagram (còn lại chỉ lớp Repository và instance guardA/guardB); `git diff --check`.

## 2026-11-23 — Report 7 Part IV: viết lại theo chuẩn Part III, sửa ảnh LOGOS, khoảng trống và mục lục

- [Report 7](deliverables/FA26SE115_Report7.docx) Part IV (Software Design Document) viết lại theo IEEE 1016-2009 và cùng giọng văn với Part III, không lặp nội dung:
  - 1.1: câu dẫn riêng cho Figure IV-1 và IV-2; 1.1.2 ghi backup định kỳ và giám sát uptime theo NFR-20; 1.1.3 đổi TB1–TB5 thành TB-01–TB-05, bỏ dòng trùng, dẫn BR-01/02/05/06/08/23 và R-02; QS-13/14 bỏ ngưỡng số.
  - 1.2 chỉ giữ dịch vụ phát triển và vận hành; 1.3 nói rõ capstone-runner vừa là Docker image vừa là Python package nên Local Node chạy được không cần Docker; 1.4 thay bảng module bằng 12 module của Database Design; Risks tách thành 1.6.
  - Mục 3: thêm bảng truy vết sequence diagram ↔ Function, Requirement, Feature của Part III (78 dòng); mỗi nhóm 3.1–3.8 có Design concern, các bước kèm mã BR/FR và ghi chú. Hình đánh số Figure IV-3.x.y để không trùng Part III; heading Sequence Diagram và "Must-Ask" thống nhất.
- Part III: NFR-51 gộp vào NFR-43, còn 50 NFR.
- Ảnh: Figure IV-1 đổi khung "LOGOS on a Linux VPS" thành "OpenAI-Scientist on a Linux VPS"; Figure IV-3 đổi frame thành "dep OpenAI-Scientist production" và artifact thành capstone-runner. Sửa ở [build_system_architecture.py](diagrams/04-system-overview/v2/build_system_architecture.py), [build_deployment_diagram.py](diagrams/04-system-overview/v2/build_deployment_diagram.py), xuất lại [System Architecture](diagrams/04-system-overview/v2/System-Architecture-Diagram.png), [Deployment](diagrams/04-system-overview/v2/Deployment-Diagram-Production.png); [README v2](diagrams/04-system-overview/v2/README.md) cập nhật. Docx thêm media mới, giữ media cũ (460).
- Bố cục Part I–IV: xoá 55 đoạn rỗng thừa; thu nhỏ theo tỉ lệ 8 ảnh cao hơn vùng chữ; đoạn chứa ảnh dùng giãn dòng đơn; heading, ảnh và nhãn "Screen layout:" giữ cùng đoạn sau, caption cắt chuỗi giữ dòng. Không còn trang trắng và heading mồ côi.
- Mục lục dựng lại từ Heading1–5 (394 dòng), số trang lấy từ bản render, tab số trang đặt trong lề để số hiển thị; sửa bookmark trùng của 2.1.x/2.2.x và tên 4.2.x cũ; bỏ dòng "Definition and Acronyms" vì thân bài không có mục này.
- Không đổi BRD/PRD/Use Case Spec: đây là trình bày tài liệu thiết kế và ảnh, requirement không đổi ngoài việc gộp NFR-51.
- Validation: docx render sang PDF bằng LibreOffice (419 trang); `pdftotext` không còn LOGOS, M01–M12, Q-xx, EC, NFR-51 trong Part IV; số trang mục lục tăng dần và ổn định sau hai lượt; media 460, 188 caption giữ nguyên; `git diff --check`.

## 2026-11-22 — Diagram: Use Case, Screen Flow theo vai trò, ERD v2/v3, Context v2

- Use Case: [draw.io](diagrams/01-use-case/AI-Research-Experimentation-Platform-Use-Case.drawio) chỉnh vị trí một số ellipse và điểm gãy đường cho bớt chồng chéo. Ảnh xuất mới là [Use case.png](<diagrams/01-use-case/Use case.png>), thay cho `AI-Research-Experimentation-Platform-Use-Case.drawio.png` và `v2/Use case.png` (đã xoá).
- Screen Flow v2: [build_role_tabs.py](diagrams/02-screen-flow/v2/build_role_tabs.py) dựng một tab cho mỗi vai trò trong [draw.io](diagrams/02-screen-flow/v2/Screen-Flow-Diagram.drawio), ô ghi "SC-xx Name" theo danh sách màn hình SC-01 đến SC-30. Ảnh: [Researcher](diagrams/02-screen-flow/v2/Screen-Flow-Researcher.png), [Project Manager](diagrams/02-screen-flow/v2/Screen-Flow-Project-Manager.png), [Reviewer](diagrams/02-screen-flow/v2/Screen-Flow-Reviewer.png), [Tenant Admin](diagrams/02-screen-flow/v2/Screen-Flow-Tenant-Admin.png), [Platform Operator](diagrams/02-screen-flow/v2/Screen-Flow-Platform-Operator.png). Bỏ PNG `Screen-Flow-Diagram-Vertical-BW.png` của v2.
- Conceptual ERD v2: [build_erd.py](diagrams/03-conceptual-erd/v2/build_erd.py) xếp entity theo khối module, trong khối dùng Graphviz trên xuống; [README](diagrams/03-conceptual-erd/v2/README.md) cập nhật. Xuất lại [PNG](diagrams/03-conceptual-erd/v2/Entity-Relationship-Diagram-Conceptual.png) và thêm bản dọc [Portrait](diagrams/03-conceptual-erd/v2/Entity-Relationship-Diagram-Conceptual-Portrait.drawio).
- Conceptual ERD v3: [build_business_erd.py](diagrams/03-conceptual-erd/v3/build_business_erd.py) rút mô hình v2 (91 entity) xuống khoảng 33 khái niệm nghiệp vụ, vẽ bằng style và router của v2. [draw.io](diagrams/03-conceptual-erd/v3/Entity-Relationship-Diagram-Business-Detailed.drawio), [PNG](diagrams/03-conceptual-erd/v3/Entity-Relationship-Diagram-Conceptual.png).
- System Context v2: [build_context_diagram.py](diagrams/12-context/v2/build_context_diagram.py) nới vùng hệ thống, chỉnh vị trí và kích thước actor, giãn khoảng cách đường; xuất lại [draw.io](diagrams/12-context/v2/System-Context-Diagram.drawio) và [PNG](diagrams/12-context/v2/System-Context-Diagram.png).
- `.gitignore` bỏ qua `plans/*`. Link trong changelog trỏ tới ảnh đã xoá được đổi sang ảnh mới.
- Không đổi BRD/PRD/Use Case Spec: đây là thay đổi bố cục và ảnh xuất của diagram. Report 7 không đổi trong đợt này.
- Validation: `xmllint --noout` sạch cho 6 file draw.io đã đổi; kiểm tra changelog không còn link tới file đã xoá; `git diff --check`.

## 2026-11-22 — Report 7 Part III: liên kết Function, NFR, BR và viết lại NFR theo chuẩn

- [Report 7](deliverables/FA26SE115_Report7.docx) Part III viết lại theo góp ý của leader: một dạng trình bày, không lặp nội dung, mã liền mạch, NFR có số đo và liên kết Function, NFR, BR.
- 3.2 đến 3.8: bỏ bảng FR. Mỗi chức năng ghi "Related feature", "Quality targets" (mã NFR) và danh sách FR dạng "FR-xx (Must, source BR-…)". FR còn lại gom vào mục "General Rules" của từng nhóm. FR đánh số lại liền mạch FR-01 đến FR-253; BR, UC, ADR, R không còn khoảng trống. "&" đổi thành "and" trong heading và mục lục.
- 4.2 Quality Attributes: 50 NFR có ngưỡng (NFR-51 sau đó gộp vào NFR-43) đo (p95, p99, thời gian, tỉ lệ) và phương pháp kiểm tra, ngưỡng lấy theo PRD §6 của bộ đặc tả. Trình bày theo IEEE 830 §3 và mẫu Wiegers: 6 mục con theo đặc tính ISO/IEC 25010 (Performance Efficiency, Reliability, Security, Usability, Maintainability, Functional Suitability), mỗi mục một câu phạm vi và một bảng; bỏ 19 đoạn tóm tắt và câu "Related requirements". Cột Source truy vết NFR về FR. Chữ "heartbeat" đổi thành health check hoặc status check.
- 5 Requirement Appendix: bảng BR thêm cột "Related requirements"; 6 BR chưa có FR được gán (BR-23, BR-60, BR-62, BR-64, BR-78, BR-81). BR-101 trùng BR-01 nên gộp vào BR-01, BR-102 đổi thành BR-101. CR-04 tham chiếu BR-02 thay vì chép lại. Mục 3.8.4 General Rules bị lạc sau 5.3 được đưa về cuối 3.8. Câu dẫn 5.3 khớp cột Type; cột UC sắp tăng dần.
- Thay đổi kéo theo: mã UC, ADR, R mới cập nhật trong Part IV và Part VI. File docx còn chứa sẵn các chỉnh sửa Part I và II trong bản làm việc; Part V không đổi.
- Tham khảo: [IEEE 830 (Wikiwand)](https://www.wikiwand.com/en/articles/IEEE_830), [SRS template Wiegers](https://www.slideshare.net/slideshow/software-requirements-specification-template-258554399/258554399), [Requirements Engineering template](https://press.rebus.community/requirementsengineering/?p=149), [Planguage](https://modernanalyst.com/Resources/Articles/tabid/115/ID/2926/Specifying-Quality-Requirements-With-Planguage.aspx).
- Validation: docx render sang PDF bằng LibreOffice, `pdftotext` kiểm tra heading 4.2.x, 50 NFR, vị trí 3.8.4; script kiểm tra mã FR/BR/NFR liền mạch và không còn "heartbeat", "BR-102"; số media giữ nguyên 458. Mục lục cần Update Table trong Word.

## 2026-11-21 — AI Research Architecture v2 (Figure IV-2) theo LOGOS_Platform

- [AI Research Architecture v2](diagrams/04-system-overview/v2/AI-Research-Architecture.html) dựng bằng [build_ai_research_architecture.py](diagrams/04-system-overview/v2/build_ai_research_architecture.py), dùng lại style và helper của `build_system_architecture_v3.py`; bản v3 ai-tier giữ nguyên. [PNG](diagrams/04-system-overview/v2/AI-Research-Architecture.png).
- Sửa theo `capstone-projects/docs/LOGOS_Platform/02-kien-truc/01-tong-quan-kien-truc.md`: Platform chỉ gửi command qua Core Gateway và nhận event có version (bỏ consult/advice trực tiếp vào AI PI); khung Scientific Core thay cho "AI research tier"; Release Gate trong Local Node thay bằng Release Airlock (ReleaseReview) phía Platform; luồng gọi LLM ghi credential lease; Local Node chỉ nhận compute request đã cấp quyền và trả aggregate; bỏ hai câu chú thích trên canvas.
- Report 7 chưa thay ảnh: người dùng tự gắn Figure IV-2.
- Validation: render PNG bằng Chrome headless (2560×1440), xem lại không có chữ đè đường.

## 2026-11-21 — Sequence v2 nhóm Administration & Monitoring: actor theo Report 7

- [Sequence v2](diagrams/08-sequence/v2/08-administration-monitoring/Sequence-Diagrams-Administration-Monitoring.drawio) chép từ bản v1, bố cục giữ nguyên; bản v1 không đổi. Actor "Platform Admin" đổi theo Report 7 III 3.2.8: Tenant Admin (01 Manage Users, 02 Configure Models, 03 Platform Settings, 06 User Detail, 07 All Projects), Tenant Admin / Platform Operator (04 Usage, Audit Log, Log Monitoring), Platform Operator (05 Admin Overview, 09 System Health, 10 Reviewer Benchmark). Ở các tab Tenant Admin, `requirePlatformAdmin` đổi thành `requireTenantAdmin` cho khớp Class v2. Tab 08 Grant or Revoke Tenant Admin đã đúng từ trước nên không đổi.
- PNG 9 tab xuất lại (scale 2) trong `diagrams/08-sequence/v2/08-administration-monitoring/`; [Report 7](deliverables/FA26SE115_Report7.docx) thay ảnh 9 hình tương ứng trong 3.8 (thêm media mới, giữ caption, không xoá hình).
- Validation: `xmllint --noout`; xem lại PNG tab 04; docx render sang PDF bằng LibreOffice, kiểm tra trang Figure 3.8.2.

## 2026-11-21 — Activity Diagram v2: lane Tenant Admin

- [Activity Diagram v2](diagrams/10-activity/v2/Activity-Diagrams.drawio) chép từ bản v1, chỉ đổi lane "Platform Admin" ở tab Administration & Monitoring thành "Tenant Admin" theo Report 7 III 3.2.8.3 (Edit Platform and Engine Settings). Các tab khác đã khớp Report 7 nên không đổi. [PNG](diagrams/10-activity/v2/08-Administration-Monitoring.png). Report 7 không có hình Activity nên không cần thay ảnh.
- Validation: `xmllint --noout`; xem lại PNG tab Administration.

## 2026-11-21 — State Machine v2 theo trạng thái trong code LOGOS

- [State Machine v2](diagrams/09-state-machine/v2/State-Machine-Diagrams.drawio) dựng từ bản v1 bằng [build_state_v2.py](diagrams/09-state-machine/v2/build_state_v2.py); bản v1 giữ nguyên. Vẽ lại 3 tab theo code `logos/services/management`:
  - Project Workspace: Draft → Data ready → Researching ⇄ Needs review, Completed (reopen), Archived (restore) theo `projects/project_status.py` và `projects/router/projects.py`.
  - Research Run: Queued, Running, Paused, Awaiting review, Budget exceeded, Completed, Failed, Stopped theo `research/models.py`, `research/stage_runs.py`, `research/orchestrator.py`.
  - AI Principal Investigator: trạng thái consultation Queued, Sent, Decided, Awaiting researcher, Failed, Applied, Stale, Endorsed, Overridden theo `research/pi/`.
  - Notifications & Integrations: bỏ chữ "proposed" ở retry vì worker đã retry. Các tab khác không đổi.
- [Report 7](deliverables/FA26SE115_Report7.docx): thay ảnh Figure 3.2.14 (Project), 3.4.15 (Research Run), 3.6.10 và 3.7 (Notification Email) bằng PNG v2; caption 3.6.10 đổi "Decision Item" thành "AI PI Consultation". Không xoá hình.
- Validation: `xmllint --noout`; xem lại PNG 3 tab vẽ lại; docx render sang PDF bằng LibreOffice, kiểm tra trang Figure 3.4.15.

## 2026-11-21 — Class Diagram v2: Tenant Admin và giá trị ProjectRole

- [Class Diagram v2](diagrams/07-class/v2/Class-Diagram-Authentication-Account.drawio) chép từ bản v1, giữ nguyên bố cục 8 tab; bản v1 không đổi. Chỉ sửa chữ: `PlatformAdmin` → `TenantAdmin` (grant/revoke/require/isTenantAdmin) cho khớp vai trò Tenant Admin trong Report 7; giá trị enum `ProjectRole` viết thường `project_manager`, `researcher`, `reviewer` như `core/roles.py`. Giữ tên Paper. Builder và [class_model.py](diagrams/07-class/v2/class_model.py) cập nhật theo; font trong builder đổi sang Arial của macOS.
- PNG 8 tab xuất lại trong `diagrams/07-class/v2/`; [Report 7](deliverables/FA26SE115_Report7.docx) thay ảnh Figure 3.1.1 … 3.8.1 Class Diagram bằng bản v2 (thêm media mới, giữ caption, không xoá hình).
- Validation: `xmllint --noout`; xem lại PNG tab Administration & Monitoring; docx render sang PDF bằng LibreOffice, kiểm tra trang Figure 3.8.1.

## 2026-11-21 — Screen Flow v2 và gắn diagram v2 vào Report 7

- [Screen Flow v2](diagrams/02-screen-flow/v2/Screen-Flow-Diagram.drawio) chép đủ 8 tab của bản cũ; chỉ tab Screen Flow - Vertical B&W được sửa theo Report 7 III 3.1.2 (SC-01 … SC-26) và route FE: gộp Email verification/Sign-in link thành Verify code, thêm Public pages, Unauthorized, Reviewer queue; đổi tên Project list, Models, Usage, Platform settings, All projects; Admin Overview mở từ Project list. Các view Run Studio (scope, search, screen, read, synthesize, hypothesize, map, write) vẫn có trong FE nên giữ nguyên. [PNG](diagrams/02-screen-flow/v2/Screen-Flow-Researcher.png).
- [Report 7](deliverables/FA26SE115_Report7.docx): thay ảnh của 7 hình bằng bản v2 (thêm media mới, giữ nguyên caption và vị trí, không xoá hình nào): Figure 3.1.1 Context ([v2](diagrams/12-context/v2/System-Context-Diagram.png)), 3.2.2.1 Use Case ([v2](<diagrams/01-use-case/Use case.png>)), 3.3.1 Screen Flow, 3.1.5 ERD ([v2](diagrams/03-conceptual-erd/v2/Entity-Relationship-Diagram-Conceptual.png)), IV-1 System Architecture ([v2](diagrams/04-system-overview/v2/System-Architecture-Diagram.png)), IV-2 Deployment ([v2](diagrams/04-system-overview/v2/Deployment-Diagram-Production.png)), IV-3 Package ([v2](diagrams/05-package/v2/Package-Diagram.png)). Kích thước giữ chiều rộng cũ, chiều cao theo tỉ lệ ảnh. Thay thêm 2 sequence đã vẽ lại: Figure 3.4.6 [Cancel and Sync Run](diagrams/08-sequence/04-research-run-orchestration/05-Cancel-and-Synchronize-Run.png) và Figure 3.8.9 [Grant or Revoke Tenant Admin](diagrams/08-sequence/08-administration-monitoring/08-Grant-or-Revoke-Tenant-Admin.png).
- Validation: `xmllint --noout` drawio; docx render sang PDF bằng LibreOffice, xem lại trang Use Case và Screen Flow.

## 2026-11-21 — Use Case Diagram bổ sung theo Report 7 — bản v2, giữ nguyên bố cục v1

- Mục đích: đối chiếu [Use Case Diagram](diagrams/01-use-case/v2/AI-Research-Experimentation-Platform-Use-Case.drawio) với Report 7 III 2.1 và 2.2.2 (65 UC), bản v2 trong `diagrams/01-use-case/v2/`, bản v1 giữ nguyên; chỉ thêm/sửa cục bộ, không di chuyển hình cũ.
- Actor: Platform Admin đổi thành Tenant Admin; thêm Platform Operator (Monitor system, Run reviewer benchmarks, kế thừa User); AI Provider (supporting) đổi thành AI Engine và nối thêm Choose the next step, Run the review loop, Compare methods.
- Use case thêm: Accept or decline an invitation (User), View project activity log, Track claim history and evidence status, Run a replication study (Researcher), Record and evaluate AI forecasts (AI Engine). Delete project đổi tên thành Delete project (owner).
- Reviewer nối thêm View project và View dataset and versions.
- [rule.md](diagrams/01-use-case/v2/rule.md) cập nhật actor và checklist 65 UC.
- Validation: vị trí ellipse và đường mới được kiểm tra tự động không chạm hình hay đường cũ; `xmllint --noout` sạch; export lại [PNG](<diagrams/01-use-case/Use case.png>) và xem lại.

## 2026-11-20 — System Overview v2 (System Architecture và Deployment) theo code LOGOS

- Mục đích: đối chiếu hai hình Report 7 IV 1.1 với code và chuẩn ký hiệu (UML 2.5 deployment, C4 container), vẽ bản v2 trong [diagrams/04-system-overview/v2/](diagrams/04-system-overview/v2/README.md). Bản v1 giữ nguyên.
- System Architecture ([builder](diagrams/04-system-overview/v2/build_system_architecture.py), [PNG](diagrams/04-system-overview/v2/System-Architecture-Diagram.png)):
  - 5 vai trò LOGOS thay cho 4 vai trò cũ.
  - Paper Engine đổi thành Writing Engine.
  - Local Node gọi Platform API qua Cloudflare, thay cho mũi tên cũ vào AI tier.
  - R2 vẽ viền liền vì production bắt buộc dùng R2.
- System Architecture: bố cục lại theo chiều đọc trái sang phải (Users → Browser → Cloudflare → Traefik → Web App/Platform API → dữ liệu → AI research tier → dịch vụ ngoài), gộp 5 vai trò vào một ô Users, bỏ nhóm Edge/Application/Data tier, mỗi dịch vụ ngoài một làn thẳng; chữ tên 16 px, mô tả và nhãn 13 px.
- Deployment ([builder](diagrams/04-system-overview/v2/build_deployment_diagram.py), [PNG](diagrams/04-system-overview/v2/Deployment-Diagram-Production.png)):
  - Thêm node `writing`, `backup`, off-site backup storage và Local Node (logos-runner).
  - Bỏ note; node vẽ bằng hình chữ nhật phẳng thay cho khối 3D.
  - Builder viết lại trên lưới thẳng hàng: chữ tên node 15 px, nhãn đường 12 px, các ô cùng cỡ theo hàng, đường ra dịch vụ ngoài đủ dài để nhãn không tràn.
  - Frame đổi thành `dep LOGOS production`.
- Không đổi BRD/PRD/Use Case Spec: chỉ sửa hình cho khớp code.
- Validation: chạy hai builder, `xmllint --noout`, export PNG bằng draw.io CLI và xem toàn hình; `git diff --check`.

## 2026-11-20 — Context Diagram v2 rà soát theo chuẩn context diagram

- Mục đích: rà lại [Context Diagram v2](diagrams/12-context/v2/README.md) theo quy tắc context diagram (DFD mức 0): một process duy nhất, external entity quanh hệ thống, luồng dữ liệu là cụm danh từ, không có data store. Vai trò đối chiếu với `LOGOS_Platform/01-san-pham/02-vai-tro-va-persona.md`.
- Thay đổi trong [builder](diagrams/12-context/v2/build_context_diagram.py):
  - Ellipse chỉ ghi tên hệ thống, bỏ dòng liệt kê Frontend, Platform API, Scientific Core.
  - Tenant Admin: hai luồng đi lane thẳng, vào đỉnh ellipse giữa bó Project Manager và bó Reviewer. Bản trước có nhãn đè lên box và route cắt qua các luồng của Reviewer. Bó Reviewer dịch sang phải để chừa chỗ.
  - `Researcher (Student)` đổi thành `Researcher (student)` theo đúng tên vai trò trong spec.
- Giữ 69 luồng theo quyết định của người dùng (không gộp).
- Không đổi BRD/PRD/Use Case Spec: chỉ sửa hình và nhãn.
- Validation: chạy builder, `xmllint --noout`, export [PNG](diagrams/12-context/v2/System-Context-Diagram.png) bằng draw.io CLI và xem toàn hình; `git diff --check`.

## 2026-11-20 — Package Diagram v2 theo cấu trúc code LOGOS

- Mục đích: v2 cũ có đường nối đè nhau, xuyên package và gộp package không có trong code. Bản vẽ lại đầu tiên dùng 12 phân hệ M01–M12 của spec. Repo không có package nào như vậy: code tách thành FE, BE `management`, AI engines (oversight cùng 5 stage), runner và shared packages. Vì vậy bản mới được vẽ theo code, như v1.
- Artifact trong [diagrams/05-package/v2/](diagrams/05-package/v2/): [builder](diagrams/05-package/v2/build_package_diagram.py), [Package-Diagram.drawio](diagrams/05-package/v2/Package-Diagram.drawio), [PNG](diagrams/05-package/v2/Package-Diagram.png), [README](diagrams/05-package/v2/README.md), [rule](diagrams/05-package/v2/rule.md). Bản v2 cũ đã xoá, bản mới đặt lại tên thư mục là v2; v1 giữ nguyên. Các entry 2026-11-19 bên dưới nói về bản v2 cũ, link của chúng giờ trỏ tới bản mới.
- So với v1:
  - Khung ngoài đổi thành `pkg LOGOS`.
  - `logos_paper` đổi thành `logos_writing`.
  - Thêm `logos_recompute`.
  - Lớp của `management` vẫn khớp contract import-linter hiện tại (logos commit 94eb2492).
- Sửa tên theo UML 2.5.1:
  - Khung `engines` tự đặt được thay bằng namespace thật: `services` gồm `management`, `logos_oversight`, `logos_runner`; `stages` gồm 5 stage.
  - Bỏ `«layer» foundation`; `db`, `core`, `infra` nằm cùng hàng, nối theo import thật.
  - `«import»` đổi thành `«use»`.
  - Quy ước ghi trong [README v2](diagrams/05-package/v2/README.md).
- Validation: chạy builder, `xmllint --noout`, export PNG bằng draw.io CLI và xem toàn hình; `git diff --check`.

## 2026-11-20 — Vẽ lại sequence Cancel and Sync Run và Grant or Revoke Tenant Admin theo LOGOS

- Mục đích: hai hình IV 3.4.6 và IV 3.8.9 trong Report 7 còn vẽ Pause và Platform Admin. Mình vẽ lại theo LOGOS: UC-M06-04 cho hủy và đối chiếu run, quyền `governance_change` cho việc cấp hoặc thu hồi vai trò.
- [sequence_flows.py](diagrams/08-sequence/sequence_flows.py):
  - Cancel and Synchronize Run: nhánh sync mở reconciliation task, hỏi Core theo command ID tối đa 5 lần trong 1 giờ, rồi gửi lại cùng command ID, áp kết quả của Core hoặc chuyển cho Platform Operator. Nhánh cancel: nếu lệnh chưa gửi thì hủy luôn và giải phóng khoản giữ; nếu đã gửi thì chuyển sang cancel requested, gửi lệnh hủy tới Core, Core xác nhận rồi mới chốt khoản giữ.
  - Grant or Revoke Tenant Admin: actor là Tenant Admin. Yêu cầu tạo ApprovalRequest; Tenant Admin thứ hai bỏ phiếu (không tự duyệt, sign-in còn mới, digest khớp); khi có AuthorityReceipt thì đổi RoleGrant, ghi `MembershipChanged` vào outbox và ghi audit.
- [build_sequence_groups.py](diagrams/08-sequence/build_sequence_groups.py): actor Tenant Admin kiểm quyền theo tenant.
- PNG: [05-Cancel-and-Synchronize-Run.png](diagrams/08-sequence/04-research-run-orchestration/05-Cancel-and-Synchronize-Run.png); file `08-Grant-or-Revoke-Platform-Admin.png` đổi tên thành [08-Grant-or-Revoke-Tenant-Admin.png](diagrams/08-sequence/08-administration-monitoring/08-Grant-or-Revoke-Tenant-Admin.png); [inventory](diagrams/08-sequence/Sequence-Groups-design.md) cập nhật link.
- Các tab admin khác vẫn để actor Platform Admin vì chưa có yêu cầu sửa. Docx chưa được chèn hình mới, người dùng tự chèn.
- Validation: generator chạy xong phần ghi drawio, chỉ 2 file drawio thay đổi. Bước kiểm report cuối generator lỗi vì đường dẫn Windows `C:/Users/ADMIN/...` cũ. Export PNG bằng draw.io CLI (tab dài dùng scale 1) và đã xem cả hai hình. `git diff --check` sạch.

## 2026-11-20 — Report 7 chương VI đồng bộ với LOGOS

- Mục đích: sửa chương VI của [Report 7](deliverables/FA26SE115_Report7.docx) theo 5 vai trò LOGOS, giữ khung và chỉ sửa chỗ mâu thuẫn.
- Xoá notice tracked "User guide synchronization notice". Bước cài đặt tạo Tenant Admin và tài khoản Platform Operator. Bảng "Who does what" có thêm dòng Platform Operator, Platform Admin đổi thành Tenant Admin (thay đổi nhạy cảm cần Tenant Admin thứ hai), Project Manager chỉ làm việc của Researcher trên các case mình phụ trách, Reviewer chỉ xem và bình luận phần được giao.
- Phần quản trị, ngân sách và mô hình kiểm soát chia việc giữa Tenant Admin (người dùng, model, key, ngân sách, mức trần chi tiêu) và Platform Operator (audit log, health, benchmark). Tiêu đề 3.5.5 đổi thành Cancel and Sync Run, 3.9.8 thành Grant or Revoke Tenant Admin.
- Giữ nguyên các mục "CONTENT TO BE ADDED" vì không thuộc phạm vi sửa mâu thuẫn.
- Validation: script assert từng chỗ sửa; 0 "Platform Admin"/"Pause" trong toàn bộ bản render; 208 file ảnh giống hệt từng byte, 210 chỗ chèn hình; LibreOffice render 420 trang, đã xem bảng vai trò ở trang 404.

## 2026-11-20 — Report 7 chương V đồng bộ với LOGOS

- Mục đích: sửa chương V của [Report 7](deliverables/FA26SE115_Report7.docx) theo LOGOS_Platform, giữ khung và chỉ sửa chỗ mâu thuẫn.
- Xoá đoạn notice tracked "Testing synchronization notice". Dòng Security testing trong bảng 2.1 thêm điều kiện cô lập tenant theo mô hình nhiều tenant của LOGOS. Các bảng phạm vi, công cụ, nhân sự, môi trường, mốc và file test case giữ nguyên vì không mâu thuẫn với đặc tả.
- Không sửa BRD/PRD/Use Case Spec vì đây là đồng bộ tài liệu, không đổi yêu cầu.
- Validation: script assert từng chỗ sửa; 208 file ảnh giống hệt từng byte, 210 chỗ chèn hình; LibreOffice render 420 trang, đã xem trang đầu chương V.

## 2026-11-20 — Report 7 dựng lại phần Database theo mô hình dữ liệu LOGOS

- Mục đích: ERD mới thay đổi lớn nên phần database của [Report 7](deliverables/FA26SE115_Report7.docx) phải dựng lại theo `LOGOS_Platform/visual/model.py` (91 entity, 108 quan hệ). Người dùng chọn cách nhóm theo phân hệ và chỉ ghi những gì đặc tả có nguồn.
- III 3.1.5: viết lại đoạn mở đầu; bảng 34 entity cũ được thay bằng bảng Module | Responsibility | Entities, gồm 12 phân hệ và Scientific Core.
- IV 2: viết lại hai đoạn giới thiệu. 2.1 gồm 4 bảng entity theo nhóm của đặc tả (Entity, Module, Kind, Description). 2.2 gồm bảng cột chung, bảng theo loại entity, quy tắc khoá tham chiếu và 12 bảng theo phân hệ (Table, Kind, Reference keys, Kind columns). Các bảng này thay thế 43 bảng cột của schema cũ. Mục lục cập nhật theo; số trang của các mục mới cần Update Field trong Word.
- Không thêm cột chi tiết vì đặc tả không định nghĩa. Hình Database Design (Figure IV-4) và hình ERD giữ nguyên để người dùng chèn bản vẽ mới.
- Validation: 208 file ảnh giống hệt từng byte, 210 chỗ chèn hình giữ nguyên; LibreOffice render, đã xem trang 2.1.1 và 2.2.1.

## 2026-11-20 — Report 7 phần I–II và chương IV đồng bộ vai trò với LOGOS

- Mục đích: người dùng cho phép sửa I–II để khớp 5 vai trò, rồi làm tiếp chương IV của [Report 7](deliverables/FA26SE115_Report7.docx). Giữ khung, chỉ sửa chỗ mâu thuẫn, không đụng hình.
- Phần I–II: FE-01.2, FE-01.3, LI-02 dùng Platform Operator và Tenant Admin; mục WBS và dòng deliverable quản trị đổi thành Tenant Admin, Platform Operator.
- Chương IV: bảng actor tách Platform Admin thành Platform Operator (sức khỏe, sự cố, khôi phục, audit, benchmark) và Tenant Admin (người dùng, model, key, cài đặt, ngân sách mặc định, cần người duyệt thứ hai); Project Manager chỉ giữ quyền Researcher trên Case mình phụ trách; Reviewer chỉ xem phần được giao. Các chỗ còn lại đổi sang Tenant Admin, riêng audit log và health sang Platform Operator. Tiêu đề, caption và mục lục 3.4.6 đổi thành Cancel and Sync Run, 3.8.9 thành Grant or Revoke Tenant Admin. Xoá 2 đoạn notice tracked của IV.
- Giữ nguyên có chủ đích: giá trị enum `paused`/`stopped` trong bảng Database Design vì mô tả đúng database script hiện có; diagram nhúng để người dùng tự chèn bản vẽ mới.
- Validation: script assert từng chỗ sửa; 0 "Platform Admin"/"Pause" trong I–IV; 208 file ảnh giống hệt từng byte, 210 chỗ chèn hình giữ nguyên; LibreOffice render 440 trang, xem bảng actor IV.

## 2026-11-20 — Report 7 chương III đồng bộ với LOGOS Platform

- Mục đích: thân chương III của [Report 7](deliverables/FA26SE115_Report7.docx) trước đây chỉ có 21 đoạn tracked "alignment notice" chèn thêm, nội dung bên dưới vẫn mâu thuẫn với đặc tả `capstone-projects/docs/LOGOS_Platform` (bản chốt 2026-11-19). Người dùng chốt: giữ khung UC/FR/màn hình, chỉ sửa chỗ mâu thuẫn; actor dùng 5 vai trò.
- Actor: bảng III 2.1 có 5 dòng: Platform Operator, Tenant Admin, Project Manager, Researcher, Reviewer. Project Manager chỉ làm việc của Researcher trên Case mình phụ trách; Researcher đọc mọi Case, sửa và chạy Case được giao; Reviewer chỉ xem phần được giao phản biện.
- Platform Admin được tách theo nhiệm vụ: Platform Operator nhận sức khỏe hệ thống, cảnh báo, audit log, log monitoring, Admin overview, reviewer benchmark (UC 64–65, FR-104, FR-258, 3.2.5.2, 3.2.8.5, 3.2.8.9); Tenant Admin nhận người dùng, model/credential, cài đặt, hạn mức chi tiêu, xem metadata dự án và usage. 3.2.8.4 chia giữa hai vai trò. Gán credential và đổi vai trò Tenant Admin cần Tenant Admin thứ hai duyệt (3.2.8.2, 3.2.8.8 đổi tên thành Grant or Revoke Tenant Admin).
- Ma trận quyền màn hình 3.1.3: cột Platform Admin thành Tenant Admin, thêm cột Platform Operator, Reviewer "Assigned only" ở dữ liệu, tài liệu, research flow.
- Run: 3.2.3.5 bỏ Pause/Resume/Stop/Abandon, còn Cancel and Sync Run.
- NFR theo PRD LOGOS: workspace read p95 ≤ 500 ms với 100 người dùng đồng thời, timeline p95 ≤ 2 giây, sẵn sàng 99,5%/tháng, RPO 15 phút, RTO 4 giờ, WCAG 2.2 AA, giao diện tiếng Việt và tiếng Anh (NFR-01, 02, 06, 18, 19, 4.1 và tóm tắt 4.2).
- Xoá 21 đoạn notice tracked trong chương III. Notice ở IV, V, VI giữ lại tới khi sửa các chương đó. Mục lục cập nhật 2 tiêu đề đổi tên.
- Không sửa: phần I–II (còn 5 chỗ "Platform Admin"), chương IV–VI, diagram nhúng.
- Validation: script khoá theo đoạn duy nhất trong chương III và assert số chỗ khớp; 0 "Platform Admin"/"Pause" còn trong III; LibreOffice render PDF 441 trang, xem bảng Actors và ma trận quyền; bản sao lưu trước khi sửa giữ ở scratchpad.

## 2026-11-20 — Conceptual ERD v2 vẽ lại, bỏ đường đè nhau

- Mục đích: bản v2 ngày 19/11 xếp 91 entity theo lưới sáu khu, đường nối vượt khu và đi chồng lên nhau nên khó đọc. Thay toàn bộ v2 bằng bản vẽ lại; không sửa artifact v1 ở thư mục cha.
- Thay đổi: [builder](diagrams/03-conceptual-erd/v2/build_erd.py) lấy `ENT`/`REL` từ `LOGOS_Platform/visual/model.py` (91 thực thể, 108 quan hệ, khớp `04-du-lieu/02-erd-khai-niem.md`); Graphviz `dot` (`rankdir=LR`) đặt vị trí, router A* lưới 10 px (luật của builder v1) vẽ đường. Style v1 giữ nguyên; bản số Crow's Foot hai đầu theo `REL`. Cập nhật [drawio](diagrams/03-conceptual-erd/v2/Entity-Relationship-Diagram-Conceptual.drawio), [PNG](diagrams/03-conceptual-erd/v2/Entity-Relationship-Diagram-Conceptual.png), [README](diagrams/03-conceptual-erd/v2/README.md), [rule](diagrams/03-conceptual-erd/v2/rule.md).
- Không đổi BRD/PRD/Use Case Spec: chỉ vẽ lại theo đặc tả đã có, không đổi requirement.
- Validation: `xmllint --noout`; kiểm tra hình học từ file drawio: 91 entity, 108 edge, 0 đoạn đè nhau, 0 đường xuyên entity, 0 đường chéo, 0 điểm nối dùng chung; export PNG bằng draw.io và xem render.

## 2026-11-19 — Context Diagram v2 tách lane Tenant Admin, loại chồng route

- Mục đích: sắp xếp lại vị trí node/connector sau khi khôi phục 69 luồng v1, tránh Tenant Admin đè lên Project Manager, Researcher hoặc các đường nối quản trị.
- Thay đổi: giữ nguyên style và geometry các thành phần v1; đưa Tenant Admin vào lane riêng phía trên trái, dùng hai route vuông góc độc lập, không giao cắt các edge còn lại.
- Validation: export lại PNG; kiểm tra 1 page/10 node/69 edge/0 dangling edge, 0 route xuyên node và 0 edge crossing/overlap, xem render trực quan, `git diff --check`.

## 2026-11-19 — Context Diagram v2 đồng bộ lại theo layout và nội dung v1

- Mục đích: sửa bản Context v2 theo phản hồi rằng bản trước đã đổi layout và rút gọn luồng quá mức. Bản mới lấy trực tiếp `main-2` của v1 làm baseline, không tạo style mới.
- Giữ nguyên geometry/style v1: ellipse 800×650, vị trí/kích thước actor hiện hữu, font Arial, monochrome, orthogonal routing và 69 source-backed exchanges. Loại cell dangling không hợp lệ của snapshot.
- Chỉ chỉnh delta cần thiết: tên hệ thống thành AI Research Experimentation Platform; mô tả trung tâm bao gồm FE, Platform API và Scientific Core/LOGOS; đổi tên external; tách Platform Admin thành Platform Operator và Tenant Admin theo vocabulary đích.
- Artifact cập nhật: [builder](diagrams/12-context/v2/build_context_diagram.py), [drawio](diagrams/12-context/v2/System-Context-Diagram.drawio), [PNG](diagrams/12-context/v2/System-Context-Diagram.png), [README](diagrams/12-context/v2/README.md), [rule](diagrams/12-context/v2/rule.md).
- Validation: `python3 -m py_compile`, generator, `xmllint --noout`, Draw.io export, kiểm tra 1 page/10 node/69 edge/0 dangling edge, so sánh geometry/style với v1 và xem render, `git diff --check`.

## 2026-11-19 — Context Diagram v2 bao phủ toàn product FE–BE–LOGOS

- Mục đích: tiếp tục bộ redraw theo biên bản bàn giao, mở rộng Context Diagram từ cách nhìn LOGOS cũ sang toàn bộ AI Research Experimentation Platform gồm FE, Platform API, Scientific Core/LOGOS, users, Local Node và external systems.
- Artifact mới: [builder](diagrams/12-context/v2/build_context_diagram.py), [drawio](diagrams/12-context/v2/System-Context-Diagram.drawio), [PNG duy nhất](diagrams/12-context/v2/System-Context-Diagram.png), [README](diagrams/12-context/v2/README.md), [rule](diagrams/12-context/v2/rule.md).
- Giữ style v1: một ellipse trung tâm, các rectangle participant/external, đường nối vuông góc có label tiếng Anh; bỏ label góc trái, không hiển thị mã M01–M12, không sửa artifact legacy ở `diagrams/12-context/`.
- Nội dung gom ở mức context, không bung package nội bộ hoặc stage engine; role vocabulary đích được ghi kèm mapping hiện tại–đích trong README/handoff.
- Validation của bản nháp trước: `python3 -m py_compile`, generator, `xmllint --noout`, export PNG bằng Draw.io, kiểm tra 1 page/10 node/19 edge/0 dangling edge. Bản nháp này đã được thay thế bởi entry đồng bộ v1 ở trên.

## 2026-11-19 — Package Diagram v2 mở rộng toàn product FE–BE–LOGOS

- Mục đích: sửa phạm vi Package v2 vì bản trước chỉ thể hiện ownership của LOGOS Platform; bản mới bao phủ FE, Platform API/backend, Platform Foundation, Scientific Core/LOGOS, Runner & Local Node và Shared LOGOS Packages.
- Artifact: [builder](diagrams/05-package/v2/build_package_diagram.py), [drawio](diagrams/05-package/v2/Package-Diagram.drawio), [PNG duy nhất](diagrams/05-package/v2/Package-Diagram.png), [README](diagrams/05-package/v2/README.md), [rule](diagrams/05-package/v2/rule.md).
- Giữ style v1: UML package folder trắng/đen, subsystem frame, dependency nét đứt đầu mở, route vuông góc; bỏ label góc trái và không hiển thị mã M01–M12. README ghi mapping giữa source package hiện tại và ownership đặc tả.
- Không sửa artifact legacy ở `diagrams/05-package/`; không vẽ class/sequence/state trong lần này.
- Validation: `python3 -m py_compile`, generator, `xmllint --noout`, Draw.io export PNG, extractor kiểm tra 1 page/0 dangling edge/không mã M01–M12 trên canvas, kiểm tra render và `git diff --check`.

## 2026-11-19 — Cập nhật biên bản bàn giao theo phạm vi toàn sản phẩm FE–BE–LOGOS

- Mục đích: bổ sung repo source thật vào baseline vẽ diagram; phân biệt rõ hiện trạng code với đặc tả đích đang được cập nhật, tránh vẽ riêng LOGOS hoặc suy diễn code cũ thành semantics mới.
- Tài liệu: [biên bản bàn giao](plans/reports/261119-1622-logos-platform-diagram-handoff.md) có hierarchy nguồn sự thật, inventory FE/API/realtime/roles, `services/management`/`runner`/`oversight`, packages, stages, infrastructure và crosswalk bắt buộc trước mỗi diagram; [quy tắc diagrams](diagrams/README.md) đã ghi phạm vi mặc định FE–BE Platform–Scientific Core/LOGOS và trạng thái hiện trạng/đích/chuyển tiếp.
- Nguồn đối chiếu: `/Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/ai-research-platform-fe`, `/Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos`, và đặc tả `/Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/docs/LOGOS_Platform`.
- Validation: kiểm tra inventory source, xác nhận FE ở `main` và LOGOS ở `dev` đều sạch tại thời điểm audit, `git diff --check`; chưa commit/push và chưa coi Use Case v2 là bản hoàn tất cho toàn sản phẩm.

## 2026-11-19 — Package Diagram v2 theo LOGOS Platform

- Mục đích: tạo package diagram mới theo ownership M01–M12 và contract/shared layers của frozen `LOGOS_Platform`, không ghi đè artifact legacy.
- Artifact mới: [builder](diagrams/05-package/v2/build_package_diagram.py), [drawio](diagrams/05-package/v2/Package-Diagram.drawio), [PNG duy nhất](diagrams/05-package/v2/Package-Diagram.png), [README](diagrams/05-package/v2/README.md), [rule](diagrams/05-package/v2/rule.md).
- Giữ nguyên style v1: UML package folder trắng/đen, khung subsystem, dependency nét đứt đầu mở, font Arial; bỏ title/label chung ở góc trái và dùng label connector tiếng Anh.
- Nội dung: 12 bounded contexts M01–M12, Scientific Core, Local Node, AI Providers & Secrets, Shared Contracts; M06 là gateway duy nhất tới Core.
- Bố cục: thêm các lane vuông góc cố định cho dependency nội bộ và boundary bên phải, nới khoảng routing để dây không chồng package hoặc tạo bó line dày.
- Hiệu chỉnh tiếp: route lại theo chuỗi dọc và attach point riêng; mũi tên kết thúc tại package đích, không đi xuyên `Core Contracts`; bỏ mã `M01`–`M12` khỏi tên hiển thị và chuẩn hóa label ngắn bằng tiếng Anh.
- Không sửa artifact legacy ở `diagrams/05-package/` ngoài `v2/`, cũng không sửa các thay đổi Report 7 đang có.
- Validation: `python3 -m py_compile`, generator, `xmllint --noout`, export PNG bằng Draw.io, geometry check không có route chéo/đi xuyên package và mọi endpoint nằm trên border đích, kiểm tra render/style sau lần route cuối và `git diff --check`.

## 2026-11-19 — Conceptual ERD v2 theo LOGOS Platform

- Mục đích: tạo bản Conceptual ERD mới theo đặc tả frozen `LOGOS_Platform`, không ghi đè diagram legacy ở thư mục cha.
- Artifact mới: [builder](diagrams/03-conceptual-erd/v2/build_erd.py), [drawio](diagrams/03-conceptual-erd/v2/Entity-Relationship-Diagram-Conceptual.drawio), [PNG duy nhất](diagrams/03-conceptual-erd/v2/Entity-Relationship-Diagram-Conceptual.png), [README](diagrams/03-conceptual-erd/v2/README.md), [rule](diagrams/03-conceptual-erd/v2/rule.md).
- Nguồn: `capstone-projects/docs/LOGOS_Platform/visual/model.py`; hình duy nhất hiển thị đầy đủ 91 thực thể và 108 quan hệ, chia thành sáu khu nghiệp vụ, giữ style Crow's Foot thuần của bản v1, label connector tiếng Anh và bỏ title góc trái.
- Không sửa: toàn bộ artifact legacy trong `diagrams/03-conceptual-erd/` ở ngoài `v2/`, cùng các thay đổi Report 7 đang có.
- Validation: `xmllint --noout`, `python3 -m py_compile`, generator count 91/108, builder idempotence, PNG export bằng Draw.io, kiểm tra render/style và `git diff --check`.

## 2026-11-11 — System Architecture Diagram: nhãn gọn và khối AI có liên kết

- Mục đích: người xem nhìn vào biết ngay mỗi khối làm gì; tách rõ các tầng và thể hiện quan hệ trong khối AI. Không đổi thành phần hệ thống.
- [Generator](diagrams/04-system-overview/build_system_architecture.py), [drawio](diagrams/04-system-overview/System-Architecture-Diagram.drawio), [PNG](diagrams/04-system-overview/System-Architecture-Diagram.png):
  - Mỗi khối chỉ còn tên và một câu mô tả việc nó làm; bỏ dòng `[Container: …]`, URL dưới tiêu đề, tiêu đề sơ đồ và các ghi chú phụ. Nhãn mũi tên chỉ còn động từ, bỏ giao thức.
  - Application tier và Data tier có khung bao như AI research tier; nền khung đổi sang xám rất nhạt `#FBFBFC`, nền trang trắng.
  - Khối AI: AI PI Service đặt trên cùng, mũi tên nét đứt "Advises" xuống từng engine; năm engine đánh số 1–5 và nối theo thứ tự stage; Platform API có mũi tên "Asks for advice" tới AI PI; dải runtime ghi rõ là lõi chung nằm trong mỗi engine. Legend giải thích thứ tự stage do Platform API mở sau khi người dùng chấp nhận kết quả.
- Lệch với [rule.md](diagrams/04-system-overview/rule.md): rule yêu cầu nhãn mũi tên ghi giao thức và mỗi khối ghi `[Container: công nghệ]`; bản này bỏ theo yêu cầu làm gọn, rule chưa sửa.
- Chưa xác định: mũi tên Local Node vẫn trỏ vào cả khối AI (repo sản phẩm hiện chỉ có front-end nên chưa kiểm tra được đích).
- Không đổi BRD/PRD/Use Case Spec vì chỉ đổi cách trình bày sơ đồ.
- Validation: chạy generator, `xmllint --noout`, export PNG bằng draw.io CLI và xem render (không đè chữ), `git diff --check`.

## 2026-11-07 — Vẽ lại System Architecture Diagram và slide Công nghệ

- Mục đích: vẽ lại sơ đồ kiến trúc tổng thể theo Report 7 mới, kiểu C4 container, nền trắng, có icon; làm lại slide Công nghệ của Review 2 để mỗi công nghệ nói rõ dùng cho phần nào.
- [System Architecture Diagram](diagrams/04-system-overview/System-Architecture-Diagram.drawio) và [PNG](diagrams/04-system-overview/System-Architecture-Diagram.png) sinh từ [generator](diagrams/04-system-overview/build_system_architecture.py) mới; icon SVG nhúng từ [icons/](diagrams/04-system-overview/icons/) (Simple Icons CC0, Tabler MIT, Dashboard Icons cho Dokploy). Sơ đồ gồm người dùng và Local Node, Cloudflare, ranh giới VPS (Traefik, tầng ứng dụng, tầng dữ liệu, tầng AI research với năm engine nối theo thứ tự stage và output từng stage, runtime band, AI PI), dịch vụ ngoài, hàng CI/CD và legend. Mỗi mũi tên có nhãn động từ kèm giao thức.
- [Builder](docs/slides/build_review2_slides.js) và [deck](docs/slides/FA26SE115_Review2.pptx): slide Công nghệ đổi sang bốn cột theo tầng (Front-end, Back-end và dữ liệu, AI và tài liệu, Hạ tầng và DevOps), mỗi mục có logo, tên và mục đích; chỉ ghi Next.js 16, React 19 và tên đầy đủ các Literature API chuyển vào ghi chú người nói; dòng môi trường đặt cuối trang. Các slide khác không đổi.
- Không đổi BRD/PRD/Use Case Spec vì chỉ vẽ lại sơ đồ theo tài liệu hiện có và đổi cách trình bày slide.
- Validation: chạy generator, export PNG bằng draw.io CLI; build deck bằng pptxgenjs, xuất PDF bằng LibreOffice và xem render slide Công nghệ (không tràn hay đè chữ); `git diff --check`. Chưa soát trực quan toàn bộ PNG sơ đồ ở độ phân giải đầy đủ.

## 2026-11-05 — Slide Review 2: stage theo tài liệu steps và gộp Agent Harness

- Mục đích: làm lại slide thuyết trình Review 2 cho dễ trình bày, bám theo tài liệu stage/step và harness do nhóm cung cấp ở `docs/example` (thư mục gitignore, không có trong repo).
- [Builder](docs/slides/build_review2_slides.js) và [deck](docs/slides/FA26SE115_Review2.pptx): bốn slide Stage 1–4 dùng bố cục một hàng cho mỗi layer, bên phải là các step kèm mã, tên và mô tả ngắn; layer có người nghiên cứu quyết định viền cam. Stage 5 (Paper) làm lại theo engine Writing: năm khối với S00–S16, chiều cao hàng theo số step, ô mã rộng hơn khi mã dài.
- Gộp hai slide "AI trong hệ thống" và "Harness engineering" thành một slide "Agent Harness": sáu bước Chuẩn bị, Kiểm tra, Sửa lỗi, Phản biện, Duyệt, Bàn giao dạng mũi tên, màu theo bên thực hiện, có vòng sửa giới hạn; thuật ngữ kỹ thuật chuyển xuống ghi chú người nói. Cập nhật slide Nội dung và ghi chú slide Kiến trúc cho khớp.
- Không đổi BRD/PRD/Use Case Spec vì chỉ thay đổi cách trình bày slide.
- Validation: build bằng pptxgenjs, xuất PDF bằng LibreOffice và xem render các slide stage và Agent Harness (không tràn chữ, deck 21 slide), `git diff --check`.

## 2026-11-05 — Soát văn phong SRS Report 7 mục III–VI

- Mục đích: chỉ sửa văn phong và ký tự trong [Report 7](deliverables/FA26SE115_Report7.docx) mục III–VI, không đổi nội dung; mục I–II giữ nguyên.
- Đã sửa 45 chỗ: bỏ dấu `;` và comma splice nối hai mệnh đề, thêm mạo từ, sửa thì, thống nhất viết hoa (Access tab, Release Gate), đổi gạch nối trong caption sang en dash, sửa khoảng trắng và dấu chấm thừa hoặc thiếu.
- Bỏ 312 cụm mã tham chiếu trong ngoặc chen giữa câu văn, ví dụ (FR-245), (FR-02, BR-02), (MSG-33), ở 197 đoạn của mục III–VI. Giữ các dòng "Related requirements", các ô bảng chỉ chứa mã và các câu dùng mã thông báo MSG-xx làm nội dung.
- Bỏ thêm mã SR-xx trong ngoặc ở cuối câu, tách các ngoặc chứa MSG-xx thành câu riêng, viết lại trạng thái dạng code trong User Guide (waiting(decision), waiting(budget_review), waiting(node_offline), ready_to_<action>) thành lời.
- Mục lục: đổi tên heading 3.8.2 thành "Execute Local Job and Release Aggregate" theo caption hình và sequence diagram 3.3.12; đánh lại số mục 1.2–1.5 của chương IV theo thứ tự xuất hiện; đổi các mục 1.1.x, 1.2–1.5 và 2.1.x của chương IV sang style Heading 3/4 để mục lục nhận. Field TOC cần Update entire table trong Word.
- Không sửa vì là nội dung: số caption trùng hoặc sai ở mục IV, đoạn 3.5.2 chép từ 3.5.1, heading 3.1.1 dính vào đoạn trước, "Office" có thể là "Offline" ở mục IV.
- Không đổi BRD/PRD/Use Case Spec vì chỉ sửa văn phong.
- Validation: so văn bản trước và sau theo từng đoạn (chỉ đổi trong mục III–VI), mở và xuất PDF bằng LibreOffice, `git diff --check`.

## 2026-11-04 — Điều chỉnh bố cục mock UI và thể hiện phân trang

- Mục đích: bỏ việc áp một bố cục main lớn/cột phụ nhỏ cho mọi màn; giữ layout tài khoản đã đăng nhập. [Danh mục và quy tắc bố cục](imageUI/README.md): Comment/Edit Comment chia 60/40, card căn trên; nút gửi/xóa và lưu/hủy nằm trong ô nhập bằng InputGroup dùng chung; dossier dùng các section xếp dọc; review rounds dùng dải R1/R2 phía trên, diff/findings toàn chiều ngang main và artifacts gọn 3 cột × 2 hàng với Compare/Download ở header; inbox ưu tiên vùng đọc quyết định. Sidebar và header của project được giữ nguyên, Run Studio vẫn là workspace toàn màn hình.
- Frontend: chỉnh các component mock `studio.tsx`, `screens.tsx`, `screens2.tsx`; Run List phân trang cục bộ 3 mục/trang từ 5 bản ghi mẫu; danh sách ngắn hiện tổng số. Thêm trạng thái page riêng cho dossier, dataset và analysis plan; không sửa authentication/membership hoặc luồng nghiệp vụ. Không đổi BRD/PRD/Use Case Spec vì đây là thay đổi trình bày mock.
- [Mapping 32 ảnh](imageUI/mock-routes.json) và [script export](tools/capture_report_mocks.cjs) chọn tab có session user/project hoặc Admin phù hợp để chụp trong layout thật. Không dùng preview độc lập; source editable nằm trong repo frontend cạnh repo docs.
- Sửa lỗi export Dataset Stage khi còn skeleton: script chờ marker đúng màn, hết skeleton và ổn định ba lần kiểm tra liên tiếp; kiểm tra lại trước/sau chụp, không ghi đè ảnh nếu màn đang tải. Chụp lại cả trạng thái gate và page của Dataset Stage.
- Rà soát trực quan đủ 32 ảnh mock sau khi sửa skeleton; Close Report gom kết quả thành danh sách đọc, đặt literature context cạnh open items, gộp đề xuất và nút hành động vào một khối cuối; giảm khung card và giữ đủ nhãn trục biểu đồ; Local Node Offline giảm chiều cao heartbeat và khoảng đệm các dòng node; chụp lại hai màn.
- Validation: xem render trên Chrome, kiểm tra chuyển Run List sang trang 2 (hiện 2 bản ghi còn lại); kiểm tra layout desktop, màn hình hẹp và dark mode. Không chạy test/build/lint. Ảnh chụp là mock UI, không phải xác nhận backend hoặc khoa học.


## 2026-11-03 — Nén sequence để mỗi hình vừa một trang A4

- Mục đích: người dùng cần mỗi sequence là một hình vừa trang A4 trong report, gọn nhưng đủ luồng. Bỏ cách tách nhiều hình đã thử trước đó (không còn tab `(k/n)` hay `split_at`).
- [Builder](diagrams/08-sequence/build_sequence_groups.py): chỉ nén những tab vượt A4: tab vừa A4 giữ khoảng dòng gốc (message 54 px, guard 70 px, viền fragment 26/48 px), 22 tab vượt A4 dùng bộ `COMPACT` (message 32 px, guard 38 px, viền fragment 16/26 px); nhãn dài xuống dòng, thêm 15 px mỗi dòng; tab nén mà vẫn vượt A4 thì tự giãn khoảng cách lifeline từ 290 px, tối đa 480 px; vị trí lifeline tính trước khi xếp dòng để biết nhãn nào xuống dòng. Lifeline đầu tiên không phải actor được đặt lùi vào trong. Flow có trigger hệ thống (Research Engines, AI PI, Local Job…) giờ vẫn đặt actor ở lifeline đầu tiên, trigger hệ thống đứng ngay sau. [Flow source](diagrams/08-sequence/sequence_flows.py): Update/Archive/Complete gộp lưu và ghi audit thành một lần ghi DB. Ghi chú trong [inventory](diagrams/08-sequence/Sequence-Groups-design.md).
- Validation: 8 file, 78 tab, `validate.py --strict --score` 0 error, 0 warning; cả 78 tab có tỉ lệ cao/rộng ≤ 1.41, 56 tab giữ khoảng dòng gốc, 22 tab nén (Accept Send Back or Rerun và Update/Archive/Complete 1.41, giãn lifeline lên 330 px). Export lại 78 PNG; xem trực quan Accept Send Back or Rerun Stage: không đè chữ, đủ 61 message.

## 2026-11-03 — Class chỉnh tay và State Diagram theo quyết định IV.3 (bước 4/4)

- [Class Diagram](diagrams/07-class/Class-Diagram-Authentication-Account.drawio) do người dùng import từ Mermaid và sắp lại bố cục; giữ bố cục đó, chỉ sửa ký hiệu UML: operation `name(args) : Type`, `*`/`_` thay cho `∗`/`#95;`, dependency mũi tên mở, realization tam giác rỗng, nền nhãn trắng, group có geometry. Thêm lại 4 operation và 2 class tham chiếu có trong model nhưng thiếu trong bản import; `EmailStatus` thêm `sending` theo IV 2.2.16. [build_class_diagrams.py](diagrams/07-class/build_class_diagrams.py) mặc định chỉ ghi Mermaid, `--drawio` mới sinh lại draw.io. Thuyết minh: [Class-Diagrams-design.md](diagrams/07-class/Class-Diagrams-design.md).
- [State Diagram](diagrams/09-state-machine/State-Machine-Diagrams.drawio) theo D-1/D-2/D-3/D-5: tab 1 là một lần đăng nhập email code (bản đã duyệt), tab 3 là vòng đời ghép nối Local Node, tab 7 là vòng đời notification email (pending/sending/sent/failed/skipped), tab 4 Research Run bỏ "Token budget exhausted → Ended": hết token budget thì Waiting(budget_review), nâng budget thì Running, review từ chối hoặc hết hạn thì Ended. Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md) và [Mermaid](diagrams/09-state-machine/State-Machine-Diagrams-Mermaid.md).
- Validation: `validate.py --strict --score` cho class và state: 0 error, 0 warning, score 0. Export 8 PNG class (scale 1) và 8 PNG state (scale 2); xem trực quan class Project, Data và state Authentication, Data, Research Run, Notifications.

## 2026-11-03 — Sửa 78 sequence theo class diagram mới (bước 3/4)

- Mục đích: mọi message gọi vào controller/service trong [sequence](diagrams/08-sequence/Sequence-Groups-design.md) dùng operation có trong [class model](diagrams/07-class/class_model.py). Trước khi sửa có 130 message dạng câu mô tả và 17 operation không có trong class. Không đổi BRD/PRD/Use Case Spec.
- [Builder](diagrams/08-sequence/build_sequence_groups.py): thêm `choices` (mỗi lựa chọn là một operand gọi operation riêng của controller và service, có kiểm tra quyền); luồng hệ thống dùng `pushUpdate(event)`; Google consent dùng `authorize(clientId, scope)`.
- [Flow source](diagrams/08-sequence/sequence_flows.py): đổi nhãn và lifeline theo class (Connector, GoogleSheetsConnector, LocalNodeAgent, ReleaseGate, ScholarlySource, ReviewerPersona, MakerPersona, IsolatedExecutor, ModelProvider); Answer Gate chuyển sang DecisionController; Comment dùng CommentService; Raise Token Budget theo D-5 (run chờ budget review, nâng budget thì resume). Tab sắp theo số mục IV; đổi tên Answer Gate, Accept Send Back or Rerun Stage, Experiment Design Stage (bỏ phần lock, đã có tab 3.5.9), View Decision Inbox (3.7.6), Manage Project Integrations and Notification Preferences; AI PI thêm 3.6.7–3.6.9.
- [Class model](diagrams/07-class/class_model.py) thêm `testIntegration`, `removeIntegration`, `setNotificationPreferences` (ProjectController), `IntegrationService.remove`, `requirePlatformAdmin` public, class tham chiếu AuthenticationService và GoogleIdentityProvider; xuất lại 8 PNG class và [Mermaid](diagrams/07-class/Class-Diagrams-Mermaid.md).
- Validation: đối chiếu bằng script 392 message gọi vào lifeline có class: 379 khớp operation, 0 câu mô tả, 0 operation thiếu (13 còn lại là reply tới actor hoặc lifeline có tên riêng `guardA : ReviewerPersona`). `validate.py --strict --score`: 8 file sequence 0 error, 0 warning, score 0; class 0 error, 80 đường cắt nhau. Script kiểm tra quy tắc: không có lỗi reply; 13 tab trên 40 message do tách nhánh (dài nhất Accept Send Back or Rerun 61). Export lại 78 PNG, xoá 15 PNG tên cũ; xem trực quan Accept Send Back or Rerun Stage đến message cuối.

## 2026-11-03 — Dựng lại 8 Class Diagram theo nội dung IV.3 đã chốt (bước 2/4)

- Mục đích: rà IV.3 cho thấy class diagram chỉ có khoảng 5 operation mỗi class, trong khi 75/78 sequence gọi operation không có trong class. Sau khi chốt nội dung IV.3 (D-1 → D-6), sửa class trước, sequence và state sửa ở bước sau. Không đổi BRD/PRD/Use Case Spec.
- Nội dung chuyển sang [class_model.py](diagrams/07-class/class_model.py); [build_class_diagrams.py](diagrams/07-class/build_class_diagrams.py) sinh [file draw.io 8 tab](diagrams/07-class/Class-Diagram-Authentication-Account.drawio) và [Mermaid](diagrams/07-class/Class-Diagrams-Mermaid.md) từ cùng model, bố cục theo hàng tự động. [Builder cũ](diagrams/07-class/build_authentication_account.py) chỉ còn là entry point; [class_diagram_pages.py](diagrams/07-class/class_diagram_pages.py) ngưng dùng. Thuyết minh: [Class-Diagrams-design.md](diagrams/07-class/Class-Diagrams-design.md#cập-nhật-2026-11-03--đồng-bộ-với-sequence-iv3).
- Nội dung thêm: operation theo từng sequence (controller và service), class Charter, Consultation, NotificationEmail, MonitoringAlert, LocalNodeStatus, WaitingReason, EndingOutcome, ResearchCaseService, Literature*, LockService, persona, BenchmarkService/BenchmarkRun và các external; `Envelope` đổi thành `ConfirmatoryResults`. Tổng 151 classifier (26 class của nhóm khác chỉ vẽ tên).
- Validation: builder chạy lại ổn định; `validate.py --strict --score`: 0 error, 0 through-vertex, 0 overlap, 76 cảnh báo đường cắt nhau (bố cục tự động). Export 8 PNG và xem trực quan Research Run, Research Engines, Data Management. Đối chiếu bằng script với sequence hiện tại: 159 message khớp, 131 dạng câu mô tả, 10 thiếu operation, 34 tới lifeline ngoài class (sẽ sửa ở bước 3 sequence).
- [Mermaid](diagrams/07-class/Class-Diagrams-Mermaid.md) mỗi khối có `%%{init}%%` nền trắng, chữ/nét đen; operation viết theo cú pháp Mermaid `name(args) Type`, `*` thay bằng `∗` và `_` bằng `#95;` để không bị hiểu là in nghiêng/đậm. Render cả 8 khối bằng mermaid-cli 11.4.2 (`-b white`) không lỗi.

## 2026-11-03 — Bổ sung 5 sequence cho use case Must còn thiếu (phương án a)

- Mục đích: đối chiếu Report7 Phần I/II với III/IV cho thấy năm use case có FR Must nhưng không có sequence trong IV.3. Theo phương án (a), FE-18/19/20 (Journal Profile, Method Comparison, Claim Ledger/Forecast/Replication) giữ sau MVP và không được vẽ; phần sửa chữ của Report7 nằm ngoài repo.
- Thêm 5 tab: [Amend a Research Case](diagrams/08-sequence/04-research-run-orchestration/17-Amend-a-Research-Case.png) (UC-28, FR-17), [Build Literature Base](diagrams/08-sequence/05-research-engines/07-Build-Literature-Base.png) (UC-38, FR-43, FR-65), [Lock an Analysis Plan and Request a Deviation](diagrams/08-sequence/05-research-engines/08-Lock-an-Analysis-Plan-and-Request-a-Deviation.png) (UC-40, FR-48, FR-49, FR-56, FR-188, FR-189), [Triage Exploration Candidates](diagrams/08-sequence/05-research-engines/09-Triage-Exploration-Candidates.png) (UC-43, FR-57–59, FR-206–208), [Run Reviewer Benchmark](diagrams/08-sequence/08-administration-monitoring/10-Run-Reviewer-Benchmark.png) (UC-65, FR-77, FR-134–138, FR-229, FR-259). Slot IV 3.4.18, 3.5.8–3.5.10 và 3.8.11 giả định report đã áp FIX-01…FIX-19.
- Đồng bộ [flow source](diagrams/08-sequence/sequence_flows.py), ghi chú trong [builder](diagrams/08-sequence/build_sequence_groups.py), [inventory](diagrams/08-sequence/Sequence-Groups-design.md) và [diagrams README](diagrams/README.md) (78 tab). Không đổi BRD/PRD/Use Case Spec: các tab chỉ hiện thực FR đã có.
- Validation: tái tạo 8 nhóm (78 tab); `validate.py --strict --score` cho cả 8 file: 0 error, 0 warning, score 0. Script kiểm tra quy tắc không có vi phạm mới; Lock an Analysis Plan dài 45 message (trên ngưỡng 40) và hai tab hai pha (Literature, Lock) bị script báo "fall-through" vì có lượt người dùng thứ hai sau `alt` quyền, giống mẫu Sign In With Email Code. Export 5 PNG mới (3 tab cao hơn 2700 px dùng `-s 1`), xem trực quan Lock, Triage và Benchmark đến message cuối.

## 2026-11-03 — Rà soát toàn bộ 73 sequence theo rule

- Mục đích: rà soát [8 file sequence](diagrams/08-sequence/Sequence-Groups-design.md) theo [rule](diagrams/08-sequence/rule.md) và sửa các chỗ vi phạm. Chỉ sửa tầng thiết kế diagram, không đổi requirement nên không sửa BRD/PRD/Use Case Spec.
- [Builder](diagrams/08-sequence/build_sequence_groups.py): nhãn Repository → Database thay "Read / persist requested data" (220 chỗ, dùng "/" ghép lựa chọn) bằng `Query records` hoặc `Write records`; 36 operand lỗi để trống nay có reply lỗi riêng Service → Controller → Web App → Actor, kết quả thành công nằm trong nhánh thành công; bỏ "/" trong các nhãn còn lại; tách hàm `interaction()` để script kiểm tra dùng chung logic.
- [Flow source](diagrams/08-sequence/sequence_flows.py): Accept/Revise/Rerun và Confirm/Overturn không còn ghi log hoặc tính metric sau nhánh từ chối; Receive Notifications dùng `opt` thay cho `alt` có nhánh rỗng; Dataset, Hypothesis, Experiment Design, Execution, Paper và Independent Review do `RunOrchestrator` kích hoạt, Execute Local Job do `Stage Engine` kích hoạt (trước đây là Researcher bấm nút, mâu thuẫn với Start Research Run, FR-14, FR-71); Charter có trigger hành động.
- Export lại cả 73 PNG; tab có `pageHeight` > 2700 px dùng `-s 1`, quy tắc ghi trong [inventory](diagrams/08-sequence/Sequence-Groups-design.md#tái-tạo).
- Report7 (3) ngoài repo: nhúng lại 68 hình sequence từ PNG mới và chèn hình còn thiếu ở IV 3.7.3 View Reviewer Queue.
- Validation: script kiểm tra quy tắc (reply về đúng caller trực tiếp, call không được trả, operand rỗng, lỗi rơi vào nhánh thành công, "/" trong call) không còn vi phạm; các cảnh báo còn lại là bước publish hợp lệ sau mọi nhánh. `validate.py --strict --score` cho 8 file: 0 error, 0 warning, score 0. Export 73/73 thành công; đã xem trực quan Create Project, Dataset Stage, Hypothesis Stage (trang scale 2 cao nhất) và Accept/Revise/Rerun đến message cuối. Ba tab vẫn dài hơn 40 message (Execute Local Job 42, Accept/Revise/Rerun 47, Approve Additional Spending 48), chưa tách `ref`.

## 2026-11-03 — Bổ sung sequence Local Node, spending, Research Dossier cho Report7 (3)

- Mục đích: đáp ứng các chỗ thiếu trong IV.3 sau khi Phần III của Report7 (2) bổ sung FR-88–98 (budget, Dossier) và mục Local Node. Nguồn: `C:/Users/ADMIN/Downloads/FA26SE115_Report7 (3).md` (bản (2) đã được sửa IV.3 theo FIX-01–14).
- Thêm 5 tab: [Pair a Local Node](diagrams/08-sequence/03-data-management/10-Pair-a-Local-Node-and-Register-Local-Data.png), [Handle an Offline or Revoked Local Node](diagrams/08-sequence/03-data-management/12-Handle-an-Offline-or-Revoked-Local-Node.png) trong [Data Management](diagrams/08-sequence/03-data-management/Sequence-Diagrams-Data-Management.drawio); [Approve Additional Spending](diagrams/08-sequence/04-research-run-orchestration/14-Approve-Additional-Spending.png), [Review and Approve a Research Dossier](diagrams/08-sequence/04-research-run-orchestration/15-Review-and-Approve-a-Research-Dossier.png), [Export a Research Dossier](diagrams/08-sequence/04-research-run-orchestration/16-Export-a-Research-Dossier.png) trong [Research Run Orchestration](diagrams/08-sequence/04-research-run-orchestration/Sequence-Diagrams-Research-Run-Orchestration.drawio). Operation lấy từ [Class Diagram](diagrams/07-class/class_diagram_pages.py) (`LocalNodeService.pair/route/revoke`, `BudgetService.recordUsage/approveSpending/expireSpending`, `DossierService.createFromAccepted/approve/exportApproved`).
- Đổi tên tab Execution Stage and Unseal Results thành [Execution Stage](diagrams/08-sequence/05-research-engines/05-Execution-Stage.png), dùng thuật ngữ disclosure của Report7 (2)/(3); luồng không đổi. Execute Local Job and Release Aggregate chuyển sang [tab 11](diagrams/08-sequence/03-data-management/11-Execute-Local-Job-and-Release-Aggregate.png), nội dung không đổi. Xoá hai PNG tên cũ.
- Đồng bộ [flow source](diagrams/08-sequence/sequence_flows.py), [builder](diagrams/08-sequence/build_sequence_groups.py) (khung fragment lồng nay được giới hạn trong khung ngoài, sửa toạ độ âm), [inventory](diagrams/08-sequence/Sequence-Groups-design.md) và [README diagrams](diagrams/README.md#08-sequence) (73 tab).
- Report7 (3): thêm IV 3.3.11–3.3.13, 3.4.15–3.4.17 với mô tả và bước có mã FR/MSG; đánh số lại state 3.3.14 và 3.4.18; nhúng 8 ảnh (gồm Execution và Paper ở 3.5.5–3.5.6); thêm câu ghi rõ Local Node, Dossier và release log chưa có bảng trong Database Design. Không sửa BRD/PRD/Use Case Spec: requirement đã có sẵn trong Phần III của report, đây là bổ sung tầng thiết kế. Local Node vẫn là thiết kế dự kiến theo [Class-Diagrams-design](diagrams/07-class/Class-Diagrams-design.md).
- Validation: tái tạo 8 nhóm (73 tab), 5 file nhóm khác không đổi byte; `validate.py --strict --score` cho cả 8 file: 0 error, 0 warning, score 0. Export PNG bằng draw.io CLI và xem trực quan từng ảnh mới/đổi đến message cuối; các tab dài dùng `-s 1` vì scale 2 bị cắt. Script áp dụng report kiểm tra mỗi chỗ thay khớp đúng một lần và phần ngoài IV.3 không đổi. Chưa mở report trong Google Docs/Word, chưa cập nhật mục lục report.
## 2026-11-03 — Làm lại slide Review 2 theo Report 7

- Mục đích: cập nhật nội dung slide theo [Report 7](deliverables/FA26SE115_Report7.docx), trực quan hoá các cơ chế chính. Giữ nguyên khung, token màu, font và helper.
- File: [build_review2_slides.js](docs/slides/build_review2_slides.js), [FA26SE115_Review2.pptx](docs/slides/FA26SE115_Review2.pptx). Deck còn 17 slide, theo đúng khung slide Review 2 ở mục 7.1 của [hướng dẫn v1.3](docs/example/Capstone_Huong-dan-chuan-bi-Review-va-Hoi-dong_v1.3.pdf). Thêm slide Research Run lifecycle. Bỏ Scope boundary, Human control, Trust boundaries. Gộp bốn actor vào một slide. Các slide Problem, Context và Solution được vẽ lại thành sơ đồ.
- Thuật ngữ: thay envelope/unseal bằng disclosure, object bằng artifact, Harness bằng AI Engine runtime. Số liệu: 190 man-day, 16 tính năng Must, 65 use case, system test 58 case (48 Passed, 9 Pending, 1 Failed). MoSCoW của FE-18/19/20 sửa theo phần I.
- Theo góp ý: bỏ slide Use case overview, slide Conceptual ERD (chỉ giữ System Architecture) và cột MoSCoW. Vẽ lại Proposed solution thành pipeline chevron, artifact và cổng người duyệt. Vẽ lại Research Run lifecycle thành sơ đồ trạng thái. Bảng demo chỉ còn ba cột Workflow, Actor, Mô tả.
- Bỏ các câu so sánh với hệ thống khác (Elicit, Julius AI, data-to-paper, The AI Scientist-v2) ở slide Problem và Proposed solution.
- Slide Q&A: thêm link hệ thống demo https://scientist.beyond8.io.vn/.
- Thay từ "run" đứng riêng bằng "lượt nghiên cứu"; giữ nguyên thuật ngữ Research Run.
- Soát văn phong lần hai: mô tả trong bảng bắt đầu bằng động từ, bỏ `;`, `·` và dấu hai chấm nối ý, bỏ nhãn lặp ở slide Proposed solution.
- Văn phong: viết chữ trên slide và speaker notes theo cách đã làm với report. Câu hoàn chỉnh, không chèn mã FR/ADR vào câu, không nối ý bằng `;` hay `·`.
- Không đổi BRD/PRD/Use Case Spec, vì đây chỉ là slide trình bày.
- Thêm section Phương pháp gồm 6 slide (sau Scope updates): bối cảnh bài toán tabular với ma trận claim type và task family, pipeline năm stage cùng vòng lặp trong stage và giữa các lượt nghiên cứu, mỗi stage một slide riêng (luồng bước bên trong gắn vai AI Engine, Code, Người; đầu vào và artifact bàn giao; vấn đề giải quyết, phương pháp, kiểm tra trước khi accept), LLM và harness (AI Engine runtime), cách chứng minh kết quả qua quality scenario. Nguồn chỉ lấy từ [Report 7](deliverables/FA26SE115_Report7.docx) phần I §2, §6, phần III §3.2–3.7, phần IV §1.1, §1.3, User Manual §3.5. Agenda thêm mục Phương pháp; deck còn 26 slide. Sắp lại trình tự cho liền mạch: Problem → Problem context (tabular) → Context → Proposed solution → Scope updates; Phương pháp gồm pipeline, năm stage, cách chứng minh; slide LLM & harness chuyển sang Thiết kế, ngay sau System architecture. Phóng to luồng bước trong các slide stage (ô cao hơn, chữ lớn hơn) để thấy rõ trình tự từng stage. Bỏ khối màu tối trên toàn deck, thay bằng nền xanh xám nhạt (soft) và peach. Vẽ lại slide Problem context thành ba cột đọc từ trái sang phải: bảng dữ liệu đầu vào với cột outcome Y, bốn loại câu hỏi, bốn dạng của cột Y; bỏ ma trận dấu tích. Bỏ thanh chú thích cuối slide này để nội dung chiếm hết chiều cao. Làm lại slide How we prove it theo từng stage: mỗi cột một stage với hàng cơ sở phương pháp và hàng kiểm tra kèm ngưỡng đạt (từ quality scenario), hàng dưới là ba cơ chế chung. Làm lại slide harness thành Harness engineering dạng sơ đồ luồng: khung harness bao quanh LLM, một việc đi qua stage spec, LLM đề xuất, ba cổng Guard, Check, Review rồi thành artifact giao cho Platform; có nhánh Must Ask lên Decision Inbox, đường trả về LLM sửa tối đa hai vòng, dải Trace và Decision Log; hàng dưới nêu vì sao cần, mỗi điểm yếu của LLM ứng với một cổng. Bỏ bảng so sánh. Sửa mũi tên hướng lên bị PowerPoint và Keynote vẽ ngược chiều (slide 8, 18, 20) bằng cách dùng flip thay cho chiều cao âm. Sửa slide Stage 5 Paper và cột Paper của slide How we prove it theo writing engine nhánh feat/writing của repo logos (stages/writing): evidence ledger, người khoá claim, AI viết bằng mark để code in số, đọc ngược theo claim đã khoá, editor và ba reviewer, người ký; reporting checklist REFORMS và TRIPOD+AI. Report 7 §3.7 giữ nguyên theo yêu cầu. Bỏ slide Research Run lifecycle vì trùng nội dung với slide Pipeline và Harness engineering; deck còn 25 slide. Rà trùng lặp toàn deck: bỏ slide Context (trùng Proposed solution) và How we prove it (trùng ô phương pháp và kiểm tra của từng stage slide; seeded-flaw bench và phạm vi lời hứa chuyển vào speaker notes); slide Pipeline & research loop vẽ năm stage nối tiếp (mỗi ô ghi stage đó làm gì) và đường vòng lặp từ Paper về Dataset qua AI PI và người chọn, dẫn vào các slide từng stage; vẽ lại thành chu trình khép kín: khung một lượt nghiên cứu, lượt kết thúc, AI PI đề xuất một trong năm bước, Researcher chọn, lượt mới (FR-14, FR-16, FR-23); Làm lại slide Problem context theo luồng của hệ thống: người dùng mang tới Research Case và bảng dữ liệu (có thể chưa có), hệ thống xác định claim type và task family, hai câu trả lời này quyết định model family, metric và protocol (FR-13, FR-15, FR-124, FR-190, FR-191). Chỉnh văn phong slide Problem context: mô tả task family mở đầu bằng chủ ngữ Y, câu bảng dữ liệu và thẻ Ngoài phạm vi viết thành câu đủ ý. Bỏ title dài trên mọi slide nội dung, dòng eyebrow phóng lớn thành title chính. Slide Harness: thêm nhãn bước và bên thực hiện (AI, Code) trên từng node, vòng sửa lại thành nhãn có khung, hàng Vì sao cần dùng huy hiệu cùng hình với cổng trong sơ đồ. Nhãn mũi tên LLM providers và Decision Inbox đặt thành nhãn có khung nằm ngay trên mũi tên. Chỉnh văn phong slide Harness: mô tả node, nhãn mũi tên, vòng sửa lại, Trace và hàng Vì sao cần viết thành câu mở đầu bằng động từ hoặc chủ ngữ rõ. Thiết kế lại slide Q&A: bỏ thẻ repo và callout xin ý kiến, dùng lời cảm ơn, chữ Q&A lớn và dải thông tin đề tài, nhóm trưởng, link demo. Slide Q&A theo hướng dẫn Review 2 mục 7.1: dải thông tin gồm liên hệ nhóm trưởng (email trong Report 7), repository github.com/openai-scientist và hệ thống demo. Nhãn mũi tên Guard lên Decision Inbox đổi thành "Hỏi người trước khi làm". Slide Stage 5 Paper làm lại theo năm khối đã đối chiếu code writing engine nhánh feat/writing (engine.py, steps/readback.py, steps/journal_fit.py, steps/draft.py, steps/review.py): Hồ sơ bằng chứng, Khoá claim, Lập kế hoạch và viết, Đọc ngược và chỉnh văn, Review sửa và ký; việc trả về bước gây lỗi chuyển sang editor ở bước review; helper stageSlide nhận nhãn nhiều bên cho một bước. Bốn slide Stage 1 đến 4 (Dataset, Hypothesis, Experiment Design, Execution), mỗi stage một slide, vẽ theo đúng các step của [thiết kế phương pháp](docs/example/2026-11-03-method-design.md) bằng helper stageFlow: cùng style ô của stageSlide, xếp hai hàng từ đầu vào tới bàn giao; mỗi ô ghi bên tham gia, cách step hoạt động, việc người quyết và dòng kiểm chứng (test chứng minh); bỏ ba thẻ dưới. Trau chuốt style ô: chỉ step người thật sự quyết mới tô cam, huy hiệu số step, dải nhấn trên đầu ô, bóng nhẹ, dải kiểm chứng có dấu ✓, ô đầu vào viền nét đứt. Rà deck theo mục tiêu Review 2 (chốt phạm vi, rà đặc tả và thiết kế, chứng minh khả thi): slide Problem context thêm lý do chọn dữ liệu dạng bảng và thẻ Ngoài phạm vi ghi không benchmark với nền tảng khác (Report 7 phần I, LI-07, EX-01, EX-08); slide Harness thêm dải Vai trò của AI và đo độ tin cậy AI reviewer bằng seeded-flaw benchmark (FR-77, FR-135 đến FR-137, FR-229); slide Scope updates chốt MVP là 16 tính năng Must; slide Progress thêm dải Bằng chứng khả thi lấy từ repo logos (năm stage engine có code và test, 13 lỗi cài sẵn, 13 case đánh giá); slide Demo bỏ ghi chú nội bộ. Làm lại slide Problem context chỉ theo Report 7 phần I §2, §4, §5: ba khối Người dùng (người mới có sẵn bảng dữ liệu), AI hiện nay (tự động hoá chưa đủ, AI phải kiểm chứng được), Hướng giải quyết (quy trình nghiên cứu từng bước); dải Giá trị cốt lõi và thẻ Ngoài phạm vi; claim type và task family chuyển vào speaker notes. Sửa văn phong slide 4 và các slide 6, 8 đến 11: viết lại các câu tắt ở cột người quyết định và dải proof thành câu trọn ý, giữ nguyên thuật ngữ và số liệu. Tăng cỡ chữ để đọc được khi chiếu: slide stage 8–11 lên tối thiểu 14.5pt (nội dung bước 16pt, tên bước 18pt) và rút gọn câu Stage 2, 3, 4 cho vừa ô; các slide 4–7, 12–14, 16, 17, 19 nâng chữ dưới 16pt lên 14–17pt, sửa nhãn tràn trên slide Harness. Thiết kế lại slide Stage 1–4 theo khung slide Paper, nguồn docs/example/2026-11-03-method-design.md: mỗi ô step ghi ai làm, vấn đề step giải quyết (lỗi người mới) và phương pháp; ba thẻ cuối là lỗi audit đã thấy, quyết định của người và kiểm chứng; bỏ hàm stageFlow cũ. Gộp slide Problem context vào slide Problem để bỏ nội dung trùng: thêm dòng Người dùng ở đầu và dải Vai trò của AI ở cuối (viết theo đoạn về LLM trong Report 7 phần I §2); phần hướng giải quyết đã có ở Proposed solution; phần ngoài phạm vi chuyển vào dòng 6 của Scope updates; deck còn 21 slide. Sửa văn phong slide Problem và Stage 1–4: câu vấn đề trong ô step viết thành câu trọn ý, thẻ Người quyết định gì mở đầu bằng động từ, tên phương pháp của Grade và Sau khi mở theo đúng tài liệu phương pháp. Nâng mọi chữ trên deck lên tối thiểu 16pt; rút gọn vài câu ở Stage 2, 4 và dòng vòng sửa của Harness cho vừa khung, căn lại ô đầu vào và bàn giao của slide Paper. Rà văn phong lần cuối sau khi nâng font: viết lại 10 câu ở các slide Stage 1–5, Harness và Demo cho tự nhiên, rõ chủ ngữ (ví dụ "Sai số họ" đổi thành FWER), giữ nguyên thuật ngữ và cỡ chữ từ 16pt. Tách Stage 5 Paper thành hai slide theo layout của Stage 1 đến 4, trình bày 18 step của writing engine (repo logos, stages/writing/engine.py và steps/), mỗi step có vấn đề, phương pháp và vai trò AI, CODE, NGƯỜI. Deck còn 22 slide. Rà văn phong hai slide Paper bằng humanizer, viết lại 16 câu cho tự nhiên, giữ nguyên thuật ngữ. Chạy lại humanizer cho cả 22 slide: bỏ cấu trúc "không phải X" ở dải Vai trò của AI, viết lại vai trò Researcher và step Sau khi mở của Execution. Làm lại slide Harness engineering: bỏ các hộp LLM providers, Decision Inbox, Platform và hàng Vì sao cần, thay bằng hai hàng thẳng cột (harness làm gì, người nghiên cứu được gì) cho sáu bước và dải phân vai AI, code, người. Rà văn phong slide Harness bằng humanizer: lợi ích bắt đầu bằng động từ, gộp ý năm stage dùng chung harness vào câu mở đầu. Thêm khung AI Engine Runtime (Harness) bọc sáu bước trên slide Harness, kèm nhãn cho biết năm stage dùng chung harness. Viết lại step 2 của Stage 3 thành "Causal claim" với vấn đề "Kết luận A gây ra B khi chỉ có dữ liệu quan sát". Viết lại step Power của Stage 3 thành "Ước tính power cao hơn thực tế vì bỏ qua tương quan giữa các biến" (theo method design: VIF, ICC). Tách slide Problem thành hai slide dạng danh sách đánh số: Bối cảnh (3 ý) và Vấn đề (4 ý), viết theo Report 7 phần I §2. Việt hoá tiêu đề toàn deck, dòng đầu slide bìa, khung năm stage và tên tính năng, giữ nguyên thuật ngữ. Việt hoá thêm slide bìa (tên đề tài tiếng Việt làm tiêu đề chính, Nhóm trưởng, Thành viên), slide Kế hoạch, Công nghệ và Q&A. Giữ nguyên thuật ngữ, tên stage, artifact và trạng thái test Passed, Pending, Failed. Bỏ slide Quy trình và vòng lặp nghiên cứu theo yêu cầu, mục Phương pháp ở Agenda đổi thành Năm stage nghiên cứu. Deck còn 22 slide. Làm lại slide Giải pháp đề xuất thành năm cột màu nhạt, mỗi cột nói stage là gì và giải quyết vấn đề gì, bỏ hàng artifact và các thẻ kỹ thuật. Slide Giải pháp đề xuất bỏ nhãn Là gì và Giải quyết, dùng câu mô tả đậm, đường kẻ mảnh và các ý bắt đầu bằng động từ. Chạy humanizer lần cuối cho Bối cảnh, Vấn đề, Giải pháp đề xuất và Harness: tách các câu ghép "nhưng/nên" thành câu ngắn, danh sách Bối cảnh/Vấn đề căn giữa theo chiều dọc. Thiết kế lại năm slide stage theo layer: mỗi layer ghi các bước làm gì (động từ, không dùng tên step trong code), vấn đề giải quyết và phương pháp làm nền; thêm dải đầu vào và bàn giao, dải người nghiên cứu quyết định; Paper gộp về một slide năm layer theo năm pha Data, Argue, Write, Verify, Export của writing engine; tên step gốc chuyển vào speaker notes. Thêm slide "AI trong hệ thống" sau Stage 5: ba vai trò AI Engine, AI PI, AI Reviewer, phần AI hỗ trợ ở từng stage và ba mức tự chủ Co-work, Milestones, Autopilot; nội dung lấy từ Report 7 phần I–II (Business Opportunity, Product Vision, FE-04.5, FE-05, FE-06 đến FE-11), không lặp luồng kiểm soát của slide Harness. Đổi nhãn "Dựa trên" thành "Phương pháp" trên các slide stage. Rà văn phong toàn deck: bỏ dấu hai chấm và dấu chấm giữa dùng để nối ý, bỏ gạch nối khoảng tuần, mô tả bước và cách xử lý rủi ro mở đầu bằng động từ, câu viết đủ ý; giữ nguyên thuật ngữ (tên stage, artifact, actor, FR term, tên phương pháp và công cụ); vòng lặp trong stage đã có ở Harness engineering nên không vẽ lại; gộp hai slide Main features thành một, bỏ năm dòng stage; slide Risks bỏ O-1, O-2 và câu hỏi staging (đã có ở Progress, Plan, Q&A); Agenda cập nhật theo. Deck còn 22 slide.
- Bỏ `docs/slides/` khỏi `.gitignore` để đưa builder, assets và file pptx vào repo.
- Validation: build bằng pptxgenjs, render qua LibreOffice ra PDF và xem từng slide; `git diff --check`.

## 2026-11-03 — Hợp nhất lịch sử cập nhật tài liệu

- Giữ cả các mục screen flow và Report 7/diagram bên dưới khi giải quyết xung đột trong [changelog](changelog.md). Chỉ hợp nhất lịch sử, không đổi requirement hay nghiệp vụ nên không cần sửa BRD/PRD/Use Case Spec.
- Validation: kiểm tra 50 liên kết trong hai phần được hợp nhất, không còn conflict marker; `git diff --check` và `git diff --cached --check` sạch. Không chỉnh sửa hoặc regenerate diagram trong lần giải quyết xung đột này.

## 2026-11-02 — Bỏ dòng example preview trên ô Writing

- Bỏ dòng [example preview] khỏi Writing workspace Page và Manuscript Page trên các tab [draw.io](diagrams/02-screen-flow/Screen-Flow-Diagram.drawio); đồng bộ [builder](diagrams/02-screen-flow/build_navigation_detail.py), các PNG liên quan, README và rule. Giữ nội dung màn hình, endpoint và bố cục; giải thích dữ liệu ví dụ giữ ở tài liệu. Không đổi requirement/nghiệp vụ.
- Kiểm nhãn XML, validator các tab Navigation và Research Run, xuất lại PNG, xem render và git diff --check.

## 2026-11-02 — Cụ thể hóa nhãn thao tác screen flow

- Thay nhãn Select chung chung bằng thao tác đúng đối tượng: duyệt run, mở run hiện tại/đã lưu, xem kết quả sàng lọc, đọc evidence card, xem chi tiết dataset/user/project, theo dõi event và đọc manuscript. Giữ endpoint, màn hình, bố cục và quyền; không thêm hành vi mới.
- Đồng bộ [builder](diagrams/02-screen-flow/build_navigation_detail.py), [draw.io](diagrams/02-screen-flow/Screen-Flow-Diagram.drawio), [bản màu có nhãn](diagrams/02-screen-flow/Screen-Flow-Diagram-Navigation-Detail.png), [B&W có nhãn](diagrams/02-screen-flow/Screen-Flow-Diagram-Navigation-Detail-BW.png), [Research Run](diagrams/02-screen-flow/Screen-Flow-Diagram-Research-Run.png), README/rule và metadata các bản không nhãn. Không cần sửa BRD/PRD/Use Case Spec. Validation riêng các bản có nhãn: 0 errors/0 warnings; xem render và git diff --check.

## 2026-11-02 — Thu gọn cả các phiên bản screen flow còn lại

- Thu khoảng cột 480 → 360 px và khoảng hàng 40 → 20 px cho các bản Navigation màu/B&W/có nhãn/không nhãn; wrap nhãn 240 px, giữ chữ và nội dung. Bỏ khoảng trống dọc dư ở ba tab gốc; xuất lại toàn bộ PNG cùng ảnh Research Run trong [folder screen flow](diagrams/02-screen-flow/README.md).
- Đồng bộ [builder](diagrams/02-screen-flow/build_navigation_detail.py), [rule](diagrams/02-screen-flow/rule.md) và draw.io. Chỉ đổi bố cục, không đổi nghiệp vụ/requirement. Kiểm render, validator riêng các bản Navigation và git diff --check.

## 2026-11-02 — Gom khoảng trống bản vertical screen flow

- Gom cột 540 → 440 px, hàng 160 → 140 px; đưa 7 stage vào vùng giữa và chia Admin thành hai cột trong [Vertical B&W](diagrams/02-screen-flow/Screen-Flow-Diagram-Vertical-BW.png). Giữ 35 Page/34 cạnh, cỡ chữ và các tab khác; đồng bộ [builder](diagrams/02-screen-flow/build_navigation_detail.py), [README](diagrams/02-screen-flow/README.md), [rule](diagrams/02-screen-flow/rule.md) và draw.io. Không đổi requirement/nghiệp vụ.
- Validation: 0 errors/0 warnings; xem PNG, kiểm nội dung/endpoint giữ nguyên, idempotence, các tab khác không đổi và git diff --check.

## 2026-11-02 — Bỏ dialog và thêm hậu tố Page cho screen flow

- Bỏ toàn bộ dialog/nhánh nội dung dialog trên tám tab của [screen flow](diagrams/02-screen-flow/Screen-Flow-Diagram.drawio), thêm Page vào từng ô màn hình. Các bản Navigation còn 35 màn hình/34 cạnh; giữ 7 stage và Writing preview. Đồng bộ [builder](diagrams/02-screen-flow/build_navigation_detail.py), [README](diagrams/02-screen-flow/README.md), [rule](diagrams/02-screen-flow/rule.md) và toàn bộ PNG trong cùng folder.
- Chỉ rút gọn trình bày; không thay requirement hay quyền nên không sửa BRD/PRD/Use Case Spec. Kiểm endpoint, không còn node dialog, hậu tố Page và git diff --check; export lại các tab.


## 2026-11-02 — Thêm screen flow đen trắng theo bố cục cột dọc

- Thêm tab **Screen Flow - Vertical B&W** vào [draw.io](diagrams/02-screen-flow/Screen-Flow-Diagram.drawio) và [PNG riêng](diagrams/02-screen-flow/Screen-Flow-Diagram-Vertical-BW.png) theo ảnh mẫu: xác thực trên cùng, phân nhánh xuống 5 cột, màn con xếp dọc; Members/Project Settings ở hàng dưới. Giữ 42 ô, 41 quan hệ, màn/dialog thật, chữ 28 px và metadata của bản B&W không nhãn; chỉ đổi bố cục/cổng/đường nối. Bảy tab trước đó giữ nguyên.
- Thêm `--vertical` vào [builder](diagrams/02-screen-flow/build_navigation_detail.py); dùng chung helper ghi tab biến thể. Cập nhật [README](diagrams/02-screen-flow/README.md) và [rule](diagrams/02-screen-flow/rule.md). Không đổi requirement/nghiệp vụ nên không sửa BRD/PRD/Use Case Spec.
- Validation riêng tab mới: 0 errors/0 warnings (0 through-vertex, 0 crossings, 0 overlaps). Đối chiếu inventory/endpoint/nội dung với source, kiểm các tab cũ và idempotence; export PNG bằng draw.io CLI và xem render; kiểm cross-reference và `git diff --check`.

## 2026-11-02 — Thêm hai phiên bản screen flow đen trắng

- Thêm **Navigation Detail - B&W** và **Navigation No Labels - B&W** trong [draw.io](diagrams/02-screen-flow/Screen-Flow-Diagram.drawio), cùng [PNG có nhãn](diagrams/02-screen-flow/Screen-Flow-Diagram-Navigation-Detail-BW.png) và [PNG không nhãn](diagrams/02-screen-flow/Screen-Flow-Diagram-Navigation-No-Labels-BW.png). Mỗi bản giữ 42 ô/41 cạnh, nội dung, hình học và cỡ chữ của bản màu; chỉ chuyển nền trắng, chữ/viền/mũi tên đen. Năm tab trước đó không thay đổi.
- Dùng chung helper clone trong [builder](diagrams/02-screen-flow/build_navigation_detail.py), thêm `--black-white`; đồng bộ [README](diagrams/02-screen-flow/README.md) và [rule](diagrams/02-screen-flow/rule.md). Chỉ đổi trình bày, không đổi requirement/nghiệp vụ nên không sửa BRD/PRD/Use Case Spec.
- Validation: mỗi tab mới 0 errors/0 warnings; đối chiếu node/edge, nội dung và geometry với bản màu; kiểm palette grayscale của PNG, generator idempotent; export SVG bằng draw.io rồi raster PNG và xem cả hai bản; kiểm link và `git diff --check`.

## 2026-11-02 — Thêm phiên bản screen flow không có nhãn mũi tên

- Thêm tab **Navigation - No Labels** trong [draw.io](diagrams/02-screen-flow/Screen-Flow-Diagram.drawio) và [PNG riêng](diagrams/02-screen-flow/Screen-Flow-Diagram-Navigation-No-Labels.png). Clone đúng 42 ô/41 cạnh của Navigation Detail, giữ bố cục/cỡ chữ; chỉ ẩn nhãn cạnh, giữ hành động trong metadata. Bốn tab cũ không thay đổi.
- Cập nhật [builder](diagrams/02-screen-flow/build_navigation_detail.py), [README](diagrams/02-screen-flow/README.md) và [rule](diagrams/02-screen-flow/rule.md). Chỉ thêm biến thể trình bày; không đổi requirement hoặc nghiệp vụ nên không sửa BRD/PRD/Use Case Spec.
- Validation: riêng tab mới 0 errors/0 warnings; kiểm node/edge geometry khớp bản có nhãn, mọi nhãn cạnh rỗng, các tab cũ giữ nguyên, generate idempotent; export SVG bằng draw.io rồi raster PNG, xem render, kiểm link và `git diff --check`.

## 2026-11-02 — Screen flow theo ảnh tham khảo và rút gọn nội dung

- Thêm **Navigation Detail** vào [Screen Flow editable](diagrams/02-screen-flow/Screen-Flow-Diagram.drawio); rút từ 78 xuống 42 ô (35 màn hình/view, 7 dialog), 41 đường điều hướng. Giữ nguyên XML ba tab Access, Project Workspace và Admin. Mỗi ô vuông là màn hình thực, dialog bo góc; nguồn truy vết qua `data-kind`/`data-source-file` trong [builder](diagrams/02-screen-flow/build_navigation_detail.py).
- Giữ 7 stage của Research Run; gộp 12 tab Writing vào Writing workspace, giữ Manuscript riêng và nhãn example preview. Lược review/activity/stop confirmation, các mode graph/canvas riêng, CRUD/xác nhận xóa, nhánh version/preview phụ, chi tiết event và vòng lặp tại chỗ. Source connection setup đại diện các bước trong cùng dialog. Giữ các màn danh sách/chi tiết và dialog chính, không tạo ô nhóm chức năng giả hay đổi quyền/nghiệp vụ; không cần sửa BRD/PRD/Use Case Spec.
- Giữ nền kem/viền cam; chữ ô 28 px, nhãn 22 px căn giữa nét nối như Context Diagram. Ô 340 × 120 px, khoảng trống dọc 40 px. Chiều cao [PNG toàn tab](diagrams/02-screen-flow/Screen-Flow-Diagram-Navigation-Detail.png) giảm 9.062 → 4.763 px (khoảng 47%); đồng bộ [PNG Research Run](diagrams/02-screen-flow/Screen-Flow-Diagram-Research-Run.png), [README](diagrams/02-screen-flow/README.md) và [rule](diagrams/02-screen-flow/rule.md).
- Bỏ đoạn scope-note phía trên ảnh theo review; giải thích scope vẫn nằm trong README. Tăng chữ ô 22 → 28 px, nhãn 18 → 22 px, nới chiều rộng ô 300 → 340 px để giữ tên đọc được; giữ 42 ô và 41 đường điều hướng.
- Validation riêng tab mới: 0 errors/0 warnings. Export SVG bằng draw.io, raster từng vùng bằng Chromium cho PNG đầy đủ; Research Run export scale 1; xem render. Kiểm inventory nguồn, giữ nguyên tab cũ, builder idempotent, liên kết tài liệu và `git diff --check`.

## 2026-11-02 — Report 7: viết lại III.1 và đồng bộ font III–VI theo I–II

- [Report 7 docx](deliverables/FA26SE115_Report7.docx): viết lại III.1
  Product Overview theo văn phong phần I–II (tên năm stage theo FE-04.2, tên
  artifact theo FE-06.5–FE-10.5, Research Dossier theo FE-14/LI-20); không
  thêm requirement mới. Phần I–II giữ nguyên (đã so khớp XML trước/sau).
- Áp thang font của I–II cho III–VI: Calibri; Heading 1/2/3 = 18/16/14,
  Heading 4, thân bài và bảng = 12, chú thích hình = 10.
- Chỉ sửa docx, không sửa `report/` (leader quản lý), nên không cần sửa
  BRD/PRD/Use Case Spec.
- Validation: render PDF bằng LibreOffice, kiểm tra trang 45–46.
- III.2: viết lại bảng 2.1 Actors theo văn phong I–II, giữ đúng bốn actor
  (Platform Admin, Project Manager, Researcher, Reviewer); cột Actors của bảng
  use case chỉ dùng bốn actor này.
  Điền bảng 2.2.2 Use Case Descriptions: 41 UC lấy từ report III §2.2, đổi
  tên theo thuật ngữ phần I (provisional/override, AnalysisPlan, Research
  Dossier); thêm UC 42–44 cho FE-20 vì report III chưa có UC nào cho FE-20
  (cần báo leader). Bổ sung 18 UC có trên [Use Case diagram](diagrams/01-use-case/AI-Research-Experimentation-Platform-Use-Case.drawio)
  nhưng chưa có trong report III (sign out, profile, project CRUD, invitation,
  activity log, documents, dataset versions, data connections, literature base,
  AI PI advice, stage output review, artifact compare, reviewer queue, mark read).
  Bảng hoàn chỉnh 62 UC, sắp theo nhóm chức năng, đánh số lại 01–62. UC do
  AI thực hiện (5 stage, review loop, next step, ML comparison, forecast) ghi
  actor `AI Engine`; bảng 2.1 vẫn chỉ 4 actor chính. Tên UC đặt đúng tên ellipse
  trên Use Case diagram; tách Update/Archive/Complete Project và Rename/Delete
  Dataset thành dòng riêng như diagram (65 UC). 10 UC không có trên diagram
  (UC-08, 14, 30, 31 của report III; invitation; activity log; 3 UC FE-20) giữ
  tên theo report III hoặc phần I.
- III.2: rà văn phong cột Use Case Description theo I–II (humanizer). Sửa 15
  mô tả (UC 01, 04, 17, 29, 32, 34, 40, 42, 46, 49, 52–55, 57) để thuật ngữ
  khớp tên UC trên diagram (preset/presence, tentative/overturn, claim ceiling,
  hand-off object, extra spend, spending ceiling/ledger); bỏ ghi chú
  "Planned after the MVP (Could)" trùng với tên UC 57. Không thêm UC, actor
  hay nội dung nghiệp vụ mới. Kiểm tra: dump lại bảng bằng python-docx.
- III.3 (đoạn mở đầu và 3.1): rà văn phong theo I–II. Viết lại đoạn mở
  chương; đoạn 3.1 nói rõ phạm vi mục và chỉ rõ quy ước dòng yêu cầu áp
  dụng cho bảng ở 3.2–3.9; viết lại cột Description của 26 màn hình SC-01–26
  thành câu bắt đầu bằng động từ; chỉnh câu ở 3.1.3, 3.1.5, NS-01/02/04–08/10
  và entity CostEntry/Comment. Không đổi ID, route, quyền hay entity.
  Bỏ mã tham chiếu chen trong văn (FR-06, FR-152, "Report IV, section 2.4"),
  bỏ mã SC trong cột Screen của bảng 3.1.3, thay trigger kỹ thuật của NS-02/04/05
  (lifespan loop, tên module) và "Alembic" ở NS-11 bằng lời mô tả.
- III.3.2 Authentication & Account: rà theo checklist văn phong SRS. Bảng yêu
  cầu: chuẩn hoá câu "shall allow", bỏ ngoặc liệt kê ở FR-03, sửa câu FR-146
  và các Rationale. Mục 3.2.1–3.2.5: thay mã màn hình SC-xx bằng tên màn hình,
  thêm nhãn "Description:", tách câu nối bằng dấu chấm phẩy, đổi
  "Requirements: FE-01 (FR-..)" thành "Related Requirements: FE-01, FR-..";
  đặt caption Figure 3.2.1 và 3.2.5 về style Heading 6 như các caption khác.
  Không đổi ID, Source, Priority, Verification hay nội dung nghiệp vụ.
- III.3.3 Project Workspace: cùng cách làm như 3.2. Bảng FR/SR: bỏ ngoặc
  "(SR-08)" và liệt kê trong ngoặc ở FR-08, FR-111; chuẩn hoá "shall allow" và
  Rationale. Mục 3.3.1–3.3.12: tên màn hình thay mã SC, nhãn "Description:",
  "Related Requirements:" không ngoặc lồng; "System rule for FE-02" thành
  "System Rule for Project Workspace". Không đổi nội dung nghiệp vụ.
- III.3.4 Data Management: cùng cách làm. Viết lại Statement/Rationale của
  FR-09–12, FR-112, FR-154–158, SR-01/02/07 và bảng Local Node (FR-79–87,
  FR-110, FR-230–242): bỏ "waiting(node_offline)", "(releases)", ngoặc liệt
  kê, dấu chấm phẩy; dòng lạc "3.12 FE-12 Local Node (Must)" đổi thành nhãn
  "Local Node Requirements:"; "System rules for FE-03" thành "System Rules for
  Data Management". Mục 3.4.1–3.4.9 theo mẫu Actor/Description/Related
  Requirements. Không đổi ID, Source, Priority hay nội dung nghiệp vụ.
- III.3.5 Research Run: cùng cách làm. Bảng FR-13–24, FR-159–169, FR-262: bỏ
  ký hiệu enum/mã kỹ thuật (dataset_first, experiment_design, ended(with_gaps),
  ended(cancelled), node_offline, budget_review, collect_more_data…) và viết
  thành lời; tên stage theo phần I (Dataset, Hypothesis, Experiment Design,
  Execution, Paper); "green/red" thành "passes/failed". Mục 3.5.1–3.5.13 theo
  mẫu Actor/Description/Related Requirements. Giữ nguyên các dòng "IMAGE TO BE
  ADDED" và mọi ID.
- III.3.6 Research Engines (bảng Dataset stage, FR-37–42, FR-113–118,
  FR-181–185): bỏ enum kỹ thuật (fit_with_limits, not_fit, three_way,
  two_way), mã chen trong câu (FR-27, BR-86), ngoặc liệt kê và dấu chấm phẩy;
  "IID" viết đầy đủ; tách FR-37, FR-42 thành nhiều câu. Không đổi ID hay
  nội dung nghiệp vụ.
- III.3: sửa các dòng nhãn bảng còn đánh số theo report/03 (3.7 FE-07, 3.8
  FE-08, 3.9 FE-09, 3.10 FE-10, 3.11 FE-11, 3.17 FE-18, 3.18 FE-19, 3.19 System
  rules summary, System rule for FE-05/FE-07) gây lệch mục lục so với heading
  thật của docx (3.6 → 3.6.1 → 3.7 AI Principal Investigator). Đổi thành nhãn
  không đánh số, ví dụ "Hypothesis Stage and Literature Base Requirements:".
- III.3: đối chiếu chương 3 với phần I–II và source code sản phẩm
  (ai-research-platform-fe @f86f175, logos @af201866).
  - 3.1.2: route màn hình SC-01–26 khớp route frontend, không sửa.
  - 3.1.5 ERD: bỏ entity FrameReview (bảng `frame_reviews` đã bị xoá bởi
    migration 20261026_0052); thêm LocalNode (`runners`), LocalNodeJob
    (`runner_jobs`), ResearchSeal (`research_seals`), CodeBundleSeal
    (`research_bundle_seals`) có trong code. Hình ERD chưa cập nhật theo.
  - Thêm bảng yêu cầu còn thiếu so với phần I, lấy từ report III §3.13–3.14 và
    viết lại theo văn phong I–II: mục mới 3.10 Budget and Cost (FE-13,
    FR-88–93, FR-243–248, SR-03/04) và 3.11 Research Dossier and Approval
    (FE-14, FR-94–98, FR-249–253). Bảng FE-15 (3.8) và FE-17 (3.9) đã có sẵn,
    chỉ viết lại câu và thêm nhãn bảng.
  - 3.6: viết lại toàn bộ bảng FE-07–11, FE-18, FE-19 (bỏ enum, mã chen như
    FR-27/FR-127/SM-17/"Open item 2", ký hiệu δ, "lane C/E"); mục 3.6.1–3.6.4
    dùng actor AI Engine như bảng Use Case.
  - Chưa có trong cả report III lẫn code: FE-20 (claim ledger, forecast,
    replication); code chưa có Dossier, Journal Profile, method comparison.
- III.4 Non-Functional Requirements, sửa nội dung theo phần I–II và code
  (chưa sửa văn phong):
  - 4.1: User interface trỏ FE-01 tới FE-20. Notification viết lại theo
    FE-15.2–15.3 và code (in-app, email do Project Manager bật theo nhóm,
    không có push). Public datasets viết rõ mục đích.
  - 4.2: cột Source đổi sang LI/FE của phần I và mục 2.2 Quality Management
    của phần II; bỏ SM, BO, PP vì docx không định nghĩa các mã này.
  - Sửa nội dung NFR-03, 05, 10, 15, 20, 21, 22, 24, 25, 31: bỏ ký hiệu trạng
    thái và thuật ngữ nội bộ, NFR-05 khớp 3.2.6 (chặn công việc AI mới khi
    chạm ngân sách), NFR-22 trace tới BR/FE/LI, dùng "provisional" và
    "override" theo phần I.
  - Bỏ câu dẫn tới mục "Open items" vì docx không có mục này.
  - Validation: đếm 58 chỗ sửa đúng dự kiến, `git diff --check`.
- III.5 văn phong: viết lại 93 business rule (câu hoàn chỉnh, bỏ dấu `;`,
  bỏ enum `co_work`, `must_ask`, `with_gaps`, `dataset_first` và thuật ngữ nội
  bộ envelope, unseal, Lane E, twin, tried ledger, SESOI, AP; "object" thành
  "artifact"; bỏ mã BR chen trong câu), CR-04, CR-05 và 13 message (MSG-18 tới
  MSG-47). Giữ nguyên ID và ý nghĩa; BR-72 (kind H, M, G) giữ nguyên vì phần I
  không định nghĩa ba loại này. Validation: 112 chỗ sửa, quét lại không còn
  ký hiệu trên, `git diff --check`.
- III.3 thống nhất thuật ngữ theo phần I: "object" thành "artifact" (FE-04.4,
  LI-06), kể cả nhóm hành động "artifact drafting"; "seal/unseal" của kết quả
  confirmatory thành "disclosure" (FE-09.2, LI-15), gồm FR-51, 52, 53, 59, 61,
  147–149, 199, 200, 201. Tên bảng CodeBundleSeal giữ nguyên vì là tên bảng
  dữ liệu. III.2: mô tả UC-46 đổi "hand-off artifact"; tên UC-17, 46, 49 còn
  "object" để khớp Use Case diagram. Validation: 32 đoạn sửa, quét lại mục 3
  không còn "object"/"unseal", `git diff --check`.
- III.5 rà thuật ngữ: phần I chỉ định nghĩa disclosure, exploratory, artifact,
  nên các thuật ngữ khác lấy theo bảng FR của chương 3: contract item, floor,
  data twin, dry run, exploration lane, tried ledger (noise threshold), reserve
  tier, fitness acceptance, IID, SESOI, AP. Sửa lại BR-13, 14, 25, 33, 50–53,
  61, 84, 91, 94 và MSG-36, 46 (15 chỗ) vì đợt trước đã đổi sang từ không có
  trong tài liệu.
- III.5 Requirement Appendix, sửa nội dung (chưa sửa văn phong):
  - 5.3: cột UC của 61 message đổi sang số use case của bảng III.2 (01–65);
    trước đó dùng cách đánh số cũ nên trỏ sai (ví dụ upload trỏ UC-06 Create
    Project, quyết định AI PI trỏ UC-17 Comment). MSG-42, MSG-43 dùng
    "provisional" và "override".
  - 5.1: BR-01 theo LI-01 (email code hoặc Google); BR-28 theo FE-15.2–15.3
    (thông báo theo cài đặt, nhắc việc cho quyết định chặn run và duyệt chi
    thêm); BR-30, BR-31 theo LI-11, bỏ "tentative" và `waiting(decision)`.
  - Validation: 69 chỗ sửa đúng dự kiến, `git diff --check`.
- III.4 văn phong: viết lại cột Purpose và Constraint của bảng 4.1, câu yêu
  cầu và tiêu chí đo của 22 NFR còn lại (câu hoàn chỉnh, không dấu `;`, dùng
  Decision Inbox, Release Gate, artifact, Research Run), và viết lại 4.2.1–4.2.6
  thành đoạn văn ngắn, mã NFR chỉ đặt ở cuối "Related requirements". Không đổi
  ID hay ý nghĩa. Validation: 64 chỗ sửa đúng dự kiến, render PDF,
  `git diff --check`.
- Nguyên tắc nguồn: code chỉ dùng để làm rõ, không làm chuẩn. Viết lại ở mức
  phần I (FE-02.3, FE-13.2, FE-15.2) các chỗ đang mô tả cơ chế riêng của code:
  FR-255, FR-93, dòng Notification ở 4.1 và mô tả 3.2.7.1 Receive Notifications.
- III.3: sắp lại mục Functional Requirements theo flow leader chốt: Platform →
  Dataset → Hypothesis → Experiment Design → Execution → Paper → Local Node.
  Flow này khớp LI-04 (pipeline 5 stage), FE-12 và thứ tự WBS ở phần II.
  - 3.2 Platform: Authentication & Account, Project Workspace, Research Run,
    AI Principal Investigator, Independent Review (FE-11), Budget and Cost,
    Notifications and Reviewer Queue, Administration. Các chức năng cũ cấp 4
    xuống cấp 5 (3.2.x.y).
  - 3.3 Dataset gồm Data Management và Dataset Stage. 3.4 Hypothesis.
    3.5 Experiment Design kèm Method Comparison (FE-19). 3.6 Execution kèm
    bảng mới FE-20 Claim Ledger, Forecast and Replication (FR-272–279, theo
    FE-20.1–20.4 và LI-17; code chưa có). 3.7 Paper kèm Journal Fingerprint
    (FE-18) và Research Dossier (FE-14). 3.8 Local Node (FE-12).
  - Thêm mô tả 3.6.1 Execution Stage (FE-09) và 3.7.1 Paper Stage (FE-10,
    FE-14) theo mẫu của các stage khác. Đánh số lại heading và chú thích hình.
  - Sửa câu giới thiệu chương 3 và mục 3.1 theo cấu trúc mới.
  - Chưa sửa: các chương khác còn dẫn số mục kiểu cũ của chính chương đó
    (IV, VI), không trỏ tới mục 3 của chương III.
  - Validation: kiểm tra outline heading, render PDF bằng LibreOffice (trang
    67, 154), `git diff --check`.
- Bỏ `report/` khỏi nguồn của Report 7: chỉ dùng phần I–II của docx và
  source code (logos @af201866, ai-research-platform-fe @f86f175). Viết lại
  các phần trước đó lấy từ report/03:
  - 3.8: bảng Collaboration and Notification theo FE-15.1–15.3. Nhắc việc
    (FR-246) chuyển từ 3.10 sang đây vì thuộc FE-15.3. Theo code, thành viên
    chọn nhóm thông báo in-app, còn email do Project Manager bật cho từng nhóm.
  - 3.9: bảng Administration and Monitoring theo FE-17.1–17.4, LI-08, LI-21.
  - 3.10: bảng Budget and Cost theo FE-13.1–13.4 và LI-21. Code có token budget
    cho mỗi run, ngân sách tháng của project, ngưỡng cảnh báo, chặn công việc mới
    khi vượt ngân sách. Chưa có hạn quyết định cho yêu cầu chi thêm (FR-91).
  - 3.11: bảng Research Dossier and Approval theo FE-14.1–14.4, LI-10, LI-20.
    Bỏ FR-253 (trùng FR-252). Code chưa có Dossier.
  - SR-03/04 và bảng System Rules Summary trỏ tới FR-244, FR-91.
  - Cột Source của bốn bảng trên ghi mục FE/LI của phần I.
  - Mô tả trong 3.8–3.9 viết lại theo mẫu Actor / Description / Related
    Requirements. "Project member" đổi thành ba vai trò, mã SC đổi thành tên
    màn hình.
  - III.2: mô tả UC-34 dùng "provisional decision" và "override" theo phần I.
    Tên UC giữ nguyên để khớp Use Case diagram.
  - Validation: kiểm tra số dòng của từng bảng, render PDF bằng LibreOffice,
    chạy `git diff --check`.
- III.3.7 AI Principal Investigator: rà nội dung theo phần I (FE-05, LI-10,
  LI-11) và code (`logos_contract/actions.py`, `logos_oversight`), rồi viết
  lại văn phong.
  - FR-150 giữ nội dung gốc của docx: floor Do Then Review chỉ cho object
    drafting, pinned là Must Ask. Code `FLOORS` có thêm acceptance; phần I
    không nêu nên không đưa vào SRS, ghi lại để báo leader.
    Bảng mức của ba preset (FR-147–149) khớp code.
  - Thuật ngữ theo phần I: preset Co-work/Milestones/Autopilot, Decision
    Inbox, Decision Log, "provisional decision" và "override" (FE-05.4/05.5);
    mức Auto/Do Then Review/Must Ask thay cho enum; bỏ mã chen (FR-263, FR-34,
    FR-92, SR-08), ký hiệu `ready_to_<action>`, `waiting(decision)`,
    `ended(with_gaps)`.
  - Code chưa có, giữ theo phần I: hành động pinned "xác nhận đơn vị quan sát
    và cấu trúc dữ liệu" (catalogue code chỉ có 8 hành động khác), Decision
    Inbox 8 loại (code `GateKind` mới có question và artifact_review), wait
    deadline của pinned item trong project settings.

- IV. Software Design Document: rà nội dung theo phần I–II và chương III
  (code chỉ để làm rõ chi tiết, không dùng `report/`).
  - Thuật ngữ: object → artifact; seal/unseal/envelope → disclosure (entity
    Envelope đổi thành "Confirmatory results"); tentative → provisional;
    overturn → override; co_work/milestones/autopilot → Co-work/Milestones/
    Autopilot; decision inbox/log → Decision Inbox/Decision Log; ResearchCase,
    Run → Research Case, Research Run; bỏ Harness, needs-you, Scribe, lane C,
    `waiting(...)`/`ended(...)` và mã SM-17/18 chưa định nghĩa, thay bằng từ
    của chương III (AI Engine, item that requires the user, complete with
    gaps). Sửa 83 ô bảng và 24 đoạn.
  - Tham chiếu: 3.8 dẫn FR-257 thay FR-103 (thiếu model/credential), thêm
    FE-17.3 cho health; bảng viewpoint "3.1 to 3.8"; "section 2"; Quality
    Scenarios và Risks đánh lại 1.1.4, 1.1.5; chuyển 2.3 Data Ownership xuống
    sau 2.2; câu mở 2.2 nói rõ 2.2 là bảng vật lý của database (giữ 40 bảng).
  - Bỏ câu "execution, paper engines và Local Node không thuộc bản phát hành"
    (trái phần I); bảng Actor: Researcher làm 5 stage, Reviewer duyệt Research
    Dossier theo approval policy.
  - Mục 3 Detailed Design: thay 51 placeholder "CONTENT TO BE ADDED" bằng mô
    tả ngắn cho class diagram và sequence diagram; sửa mô tả State Diagram
    3.4.15 thành Research Run (trước ghi nhầm Dossier). Chưa xếp lại 3.x theo
    flow leader (người dùng chọn để sau).
  - Validation: kiểm tra lại bằng python-docx (không còn thuật ngữ cũ ngoài
    tên cột code), `git diff --check` sạch.

- IV Figure IV-1: sửa [System Architecture Diagram](diagrams/04-system-overview/System-Architecture-Diagram.drawio)
  theo màu trung tính (xám–navy, bỏ 27 icon logo nhiều màu, bỏ shadow);
  thêm Execution Engine, Paper Engine và Local Node (gửi aggregates qua
  HTTPS) cho khớp IV 1.1.1; đổi "Harness runtime" thành "AI Engine runtime";
  cập nhật legend. Export lại PNG bằng draw.io CLI và thay ảnh trong docx.

- IV Figure IV-3: cập nhật [build_package_diagram.py](diagrams/05-package/build_package_diagram.py)
  theo code hiện tại (logos @af201866), vẫn chia theo service và giữ style UML
  package đen trắng: thêm `runners` vào management (đúng layer import-linter),
  engines đủ `logos_oversight` + 5 stage (thêm `logos_execution`,
  `logos_paper`), thêm service `runner` (`logos_runner`, data job runner của
  Local Node), packages thêm `logos_discovery`, `logos_analysis`,
  `logos_tables` với phụ thuộc theo pyproject.toml. Sửa câu dẫn IV 1.2 cho
  khớp hình (hình theo package code, bảng là module khái niệm). Chạy builder,
  export PNG bằng draw.io CLI, thay ảnh trong docx.

- IV Figure IV-2: thêm container `execution` (image capstone-execution,
  volume execution_runs, gọi từ api qua HTTP) vào [Deployment Diagram](diagrams/04-system-overview/Deployment-Diagram-Production.drawio)
  theo `deploy/docker-compose.prod.yml` (logos @af201866); export lại PNG và
  thay ảnh trong docx. Sửa bảng node (1.1.2) và bước Deployment (1.5): thêm
  execution, Deploy workflow build bảy image gồm capstone-execution và
  capstone-runner (runner của Local Node, không chạy trên VPS).

- IV mục 2 Database Diagram: cập nhật LAYOUT trong
  [build_db_diagram.py](diagrams/06-database/build_db_diagram.py) theo schema
  SQLAlchemy của `services/management` (logos @af201866): thêm `runners`,
  `runner_jobs`, `research_seals`, `research_bundle_seals`, bỏ `frame_reviews`
  (43 bảng, 78 khoá ngoại). Sinh lại [Database-Diagram.drawio](diagrams/06-database/Database-Diagram.drawio),
  export PNG ở scale 1 (scale 2 bị cắt phần dưới) và thay ảnh trong docx.
  Mục 2.2: thêm 4 bảng mới, bỏ bảng frame_reviews, đánh số lại 2.2.1–2.2.43;
  đồng bộ cột `dataset_versions` (storage, runner_id, disclosure; storage_key
  không bắt buộc), `research_runs.round`, `run_artifacts.primary`,
  `platform_settings.values`, `engine_settings.values`, bỏ
  `research_contexts.front_matter` và `stage_runs.input_refs`.
- III 3.1.5 ERD khái niệm: cập nhật [build_erd.py](diagrams/03-conceptual-erd/build_erd.py)
  theo cùng schema (bỏ FrameReview; thêm Lock, BundleLock, LocalNodeRunner,
  DataJob), sinh lại [Entity-Relationship-Diagram-Conceptual.drawio](diagrams/03-conceptual-erd/Entity-Relationship-Diagram-Conceptual.drawio)
  (33 entity, 58 quan hệ), export [PNG](diagrams/03-conceptual-erd/Entity-Relationship-Diagram-Conceptual.png) và thay ảnh Figure 3.1.5 trong docx. Câu "frame
  reviews" ở class diagram 3.6.1 chưa sửa theo yêu cầu bỏ qua class diagram.
- IV văn phong (113 chỗ, theo checklist đã dùng cho III): bỏ mã FR/NFR/ADR/R
  trong câu văn và ô mô tả (giữ ở cột ID/FE/ADR), bỏ tham chiếu "section x"
  và "Report II/III", thay `;` nối ý bằng câu hoặc dấu phẩy, viết lại câu cụt
  ở bảng rủi ro, bỏ câu "figures are placeholders" và "drawn from … this
  report" ở mô tả state diagram; câu dẫn IV-1 sửa "three" thành năm stage
  engine và nhắc Local Node cho khớp hình. Không đổi nội dung nghiệp vụ nên
  không sửa BRD/PRD/Use Case Spec.
- V nội dung: bảng 2.2 Test Levels đổi hàng Interface/End-to-end thành
  System/Security cho khớp bảng 2.1 Testing Types. Đã đối chiếu với code:
  pytest 8.4.2 (uv.lock), Vitest 5.0.3 (package.json), CI GitHub Actions có
  PostgreSQL service, script system test `deliverables/tests/run_system_test.py`
  và hai file Excel Report5 đều đúng, không cần sửa.
## 2026-11-02 — Bổ sung Local Node vào Use Case Diagram

- Khôi phục UC-08, UC-30, UC-31 theo [Report III](report/03-software-requirements-specification.md), thêm Local Node là supporting actor cho pairing và aggregate release, gom cụm Manage local data processing ở gần dataset. Khôi phục UC-14; view có đủ 41 UC chính thức và 9 actor.
- Chỉ aggregate được phép rời node; UC-31 mô tả xử lý offline/revoked bởi người dùng/nền tảng, không gán quyền quyết định cho node. Bổ sung supporting actor vào đặc tả UC-08/30 và đồng bộ [rule](diagrams/01-use-case/rule.md).
- Cập nhật [draw.io](diagrams/01-use-case/AI-Research-Experimentation-Platform-Use-Case.drawio) và [PNG editable](<diagrams/01-use-case/Use case.png>); không thêm requirement ngoài BRD/PRD. Validation: 41 mã duy nhất, 9 actor, endpoint hợp lệ; PNG nhúng khớp source; xem render; validator 0 errors/145 warnings (còn cảnh báo bố cục); git diff --check.


## 2026-11-02 — Gom cụm cộng tác và bình luận

- Thêm Manage collaboration với View comments, Comment on an object (UC-37), Edit own comment và Delete own comment trong [Use Case](diagrams/01-use-case/AI-Research-Experimentation-Platform-Use-Case.drawio). Researcher/Reviewer nối vào cụm; PM kế thừa Researcher. Sửa/xóa chỉ bình luận của tác giả.
- Đồng bộ hành vi bổ trợ trong [UC-37](report/03-software-requirements-specification.md), [rule](diagrams/01-use-case/rule.md) và [PNG editable](<diagrams/01-use-case/Use case.png>). Không gán mã UC mới; không thay requirement BRD/PRD.
- Validation: kiểm endpoint, xem render, xác nhận ảnh nhúng khớp source, git diff --check. Sơ đồ vẫn còn cảnh báo đường nối/bố cục.


## 2026-11-02 — Đưa decision log về gần từng chức năng

- Thay ellipse nhận sáu đường dài bằng sáu bản hiển thị cục bộ của cùng Record research decision trong [Use Case](diagrams/01-use-case/AI-Research-Experimentation-Platform-Use-Case.drawio); liên kết bằng metadata, không tạo chức năng mới. Cập nhật [rule](diagrams/01-use-case/rule.md) và [PNG](<diagrams/01-use-case/Use case.png>).
- Chỉ đổi bố cục; không cần sửa BRD/PRD/Use Case Spec. Validation: xem render, kiểm endpoint và reference, ảnh nhúng khớp source; giữ 10 include và 5 extend trong source hiện tại.


## 2026-11-02 — Sửa quan hệ và tên Use Case theo ảnh review

- Sửa Test data connection về Manage data connections; bỏ generalization của Comment on an object với Findings và nối Researcher/Reviewer trực tiếp; Project Manager kế thừa Researcher.
- Gom Record research decision về một ellipse, giữ sáu include; bổ sung AI Provider hỗ trợ Dataset/Execution theo [Report IV](report/04-software-design-document.md).
- Thống nhất sentence case, chuyển điều kiện owner/release khỏi tên sang metadata; làm rõ Local Node chỉ bị lược khỏi view tại [rule.md](diagrams/01-use-case/rule.md), không bị loại khỏi MVP.
- Cập nhật [editable source](diagrams/01-use-case/AI-Research-Experimentation-Platform-Use-Case.drawio) và [PNG editable](<diagrams/01-use-case/Use case.png>). Không đổi requirement BRD/PRD; giữ tập UC ID trong source người dùng hiện tại.
- Validation: không mất endpoint; PNG nhúng khớp source; xem render; validator 0 errors/136 warnings (còn cảnh báo bố cục, gồm boundary containment); git diff --check.


## 2026-11-02 — Generate và commit toàn bộ cập nhật diagram

- Generate lại [System Context](diagrams/12-context/System-Context-Diagram.drawio)
  từ [snapshot](diagrams/12-context/functional_scope.json) bằng
  [builder](diagrams/12-context/build_context_diagram.py); export lại
  [PNG editable context](diagrams/12-context/System-Context-Diagram-main-2.drawio.png)
  và [PNG editable Use Case](<diagrams/01-use-case/Use case.png>).
- Ghi nhận toàn bộ chỉnh sửa [Use Case editable](diagrams/01-use-case/AI-Research-Experimentation-Platform-Use-Case.drawio):
  thêm hai supporting actor nguồn tài liệu/dữ liệu, các ellipse hỗ trợ và
  quan hệ include/extend cho tài liệu, thông báo, review, dataset version
  và ghi nhận quyết định. Đồng bộ [quy tắc Use Case](diagrams/01-use-case/rule.md)
  và [quy tắc context](diagrams/12-context/rule.md). Các view trình bày chi tiết
  chức năng đã có trong [Report III](report/03-software-requirements-specification.md),
  không thêm requirement hay đổi quyền/flow nghiệp vụ; không cần sửa BRD/PRD/Use Case Spec.
- Giữ việc xóa HTML bố cục thử và checklist Use Case cũ; thay liên kết checklist
  bằng tài liệu đang tồn tại. Chuyển 9 liên kết lịch sử tới slide/tài liệu ngoài
  repository thành tham chiếu văn bản để không còn liên kết file hỏng.
- Validation: builder idempotent; ba tab context còn lại giữ nguyên so với HEAD.
  Validator context `main-2`: 0 errors/0 warnings; toàn file: 0 errors/23 warnings
  ở tab cũ. Use Case: 0 errors/125 warnings (19 through-vertex, 1 crossing,
  105 overlaps, gồm boundary chứa các ellipse); giữ bố cục editable hiện có.
  Export PNG bằng draw.io CLI, chạy `repair_png.py` và xem hai bản render.
  Kiểm tra cross-reference và `git diff --check` trước commit.
  Doclint còn lỗi thuật ngữ lịch sử trong changelog; không coi toàn bộ doclint là đạt.

## 2026-11-02 — Căn LLM ngang Local Node và tách cụm mũi tên khỏi Admin

- Đưa Large Language Model Provider tới x=2700, y=1680: hạ thêm 80 px
  để cùng hàng Local Node và kéo vào trong 130 px. Dời cổng trên ellipse
  từ x=1920–1950 sang x=1850–1880 để cách cụm Admin; giữ sáu luồng,
  nội dung, các actor khác và ba tab còn lại.
- Đồng bộ [builder](diagrams/12-context/build_context_diagram.py),
  [draw.io](diagrams/12-context/System-Context-Diagram.drawio),
  [PNG editable](diagrams/12-context/System-Context-Diagram-main-2.drawio.png)
  và [quy tắc](diagrams/12-context/rule.md). Không đổi BRD/PRD/Use Case Spec
  vì chỉ điều chỉnh geometry, không đổi nghiệp vụ.
- Validation: chạy builder, export và xem PNG; validator tab main-2 đạt
  0 errors/0 warnings, 0 crossings/overlaps. So sánh XML: chỉ ô LLM và
  sáu đường nối thay đổi, hai ô dưới cùng y=1680; phần còn lại giữ nguyên.
  Link entry hợp lệ; `git diff --check` đạt.

## 2026-11-02 — Hạ Large Language Model Provider để cân bố cục

- Hạ ô Large Language Model Provider 120 px (y=1480 → 1600), giữ x,
  kích thước, nội dung và sáu luồng; giữ nguyên mọi actor khác và ba tab còn lại.
- Đồng bộ [builder](diagrams/12-context/build_context_diagram.py),
  [draw.io](diagrams/12-context/System-Context-Diagram.drawio),
  [PNG editable](diagrams/12-context/System-Context-Diagram-main-2.drawio.png)
  và [quy tắc](diagrams/12-context/rule.md). Không đổi BRD/PRD/Use Case Spec
  vì chỉ điều chỉnh vị trí, không đổi nghiệp vụ.
- Validation: chạy builder, export và xem ảnh; validator tab main-2 có
  0 errors/0 warnings, 0 crossings/overlaps. So sánh XML: chỉ ô mô hình
  và sáu đường nối thay đổi, nhãn và phần còn lại giữ nguyên.
  Link entry hợp lệ; `git diff --check` đạt.

## 2026-11-02 — Chuyển Local Node sang bên trái để cân bố cục

- Đặt Local Node dưới bên trái (x=500, y=1680), chuyển bốn đường nối
  sang cạnh phải và đi lên đáy ellipse qua hành lang riêng. Giữ toàn bộ
  nội dung, chiều luồng, các actor khác và ba tab còn lại.
- Đồng bộ [builder](diagrams/12-context/build_context_diagram.py),
  [draw.io](diagrams/12-context/System-Context-Diagram.drawio),
  [PNG editable](diagrams/12-context/System-Context-Diagram-main-2.drawio.png)
  và [quy tắc](diagrams/12-context/rule.md). Không sửa BRD/PRD/Use Case Spec
  vì chỉ đổi bố cục, không đổi nghiệp vụ.
- Validation: chạy builder, export và xem PNG; validator tab main-2 đạt
  0 errors/0 warnings, 0 crossings/overlaps. So sánh XML xác nhận chỉ đổi
  hộp Local Node và geometry/style bốn đường nối, giữ nguyên nhãn và các
  phần còn lại. Link entry hợp lệ; `git diff --check` đạt.

## 2026-11-02 — Tách chi tiết bốn nhóm trao đổi bên phải context

- Chỉ tách 8 luồng gộp của Literature & Evidence Sources, External Data
  Sources, Platform Administrator và Large Language Model Provider thành
  24 luồng cụ thể: tra cứu/xác minh tài liệu, browse/preview/import dữ liệu,
  cấu hình/quản trị/giám sát, điều phối/sinh đề xuất/review bằng mô hình.
  Tổng view 69 luồng; giữ 75 chức năng nguồn, ba tab khác và toàn bộ cell
  ngoài bốn actor này. Không đổi BRD/PRD/Use Case Spec vì chỉ phân rã cách
  trình bày các trao đổi đã có, không thêm requirement.
- Đồng bộ [snapshot](diagrams/12-context/functional_scope.json),
  [builder](diagrams/12-context/build_context_diagram.py),
  [draw.io](diagrams/12-context/System-Context-Diagram.drawio),
  [PNG editable](diagrams/12-context/System-Context-Diagram-main-2.drawio.png)
  và [quy tắc](diagrams/12-context/rule.md).
- Validation: chạy builder, export PNG bằng draw.io và xem ảnh render;
  tab main-2 có 0 errors/0 warnings, 0 crossings/overlaps. Toàn file có
  0 errors và 23 cảnh báo sẵn có trên tab cũ. So sánh XML xác nhận ba tab
  khác và 52 cell ngoài phạm vi giữ nguyên; bao phủ đủ 75 mã nguồn.
  Kiểm tra link trong entry này và `git diff --check` đạt.

## 2026-11-02 — Sửa ngữ nghĩa nhãn, bỏ viết tắt và bổ sung duyệt hồ sơ

- Đổi `Manage …` thành cụm danh từ chỉ requests/settings/data; viết rõ
  kết quả kiểm tra thay vì tên hoạt động. Thay AI/PI/ML/LLM và tên artifact
  CamelCase bằng nhãn đầy đủ/dễ đọc; actor hiển thị Large Language Model
  Provider và Platform Administrator, giữ key nguồn ổn định.
- Đổi nhãn mở kết quả thành `Confirmatory results and disclosure status`
  (Report7 I FE-09.2/LI-15); hệ thống gửi `Independent review reports`.
  Thêm `Research dossier approval decisions` từ Project Manager vào hệ thống
  theo FE-14.2, không tạo requirement mới. Tổng 53 luồng, bao phủ 75 chức năng
  nguồn; FE-14.2 nay có cả tương tác Reviewer lẫn Project Manager.
- Đồng bộ [snapshot/nhãn](diagrams/12-context/functional_scope.json),
  [builder](diagrams/12-context/build_context_diagram.py),
  [draw.io](diagrams/12-context/System-Context-Diagram.drawio),
  [PNG](diagrams/12-context/System-Context-Diagram-main-2.drawio.png) và
  [quy tắc](diagrams/12-context/rule.md). Không đổi BRD/PRD/UC vì chỉ sửa cách
  biểu diễn cho khớp nguồn, giữ bố cục và thứ tự input/output hiện tại.
- Validation: xem PNG nhãn mới vừa đường; 53 edge có nhãn/endpoint hợp lệ,
  không còn acronym/tên artifact nội bộ trên view; 75 mã nguồn còn đủ,
  ba tab khác giữ nguyên. Validator toàn file 0 errors, 23 cảnh báo tab cũ,
  0 crossings/overlaps; tab sửa riêng 0 errors/0 warnings;
  `git diff --check` sạch.

## 2026-11-02 — Làm thẳng mũi tên cạnh phải Researcher

- Căn cổng của 10 output cạnh phải Researcher cùng y với đường nối,
  bỏ các gấp khúc nhỏ sát hộp. Giữ nhãn native giữa dây và các luồng khác.
- Đồng bộ [builder](diagrams/12-context/build_context_diagram.py),
  [draw.io](diagrams/12-context/System-Context-Diagram.drawio),
  [PNG](diagrams/12-context/System-Context-Diagram-main-2.drawio.png) và
  [quy tắc](diagrams/12-context/rule.md); không đổi BRD/PRD/UC.
- Validation: xem ảnh crop cạnh phải Researcher, mũi tên ngang thẳng;
  validator 0 errors, 23 cảnh báo through-vertex trên tab cũ,
  0 crossings/overlaps; `git diff --check` sạch.

## 2026-11-02 — Thu hẹp chiều ngang context

- Kéo các actor phải vào 470 px, ellipse sang trái 230 px, PM vào 100 px;
  rút chiều dài các nhánh ngang. Giữ kích thước hộp/ellipse, font và cách
  tách input ở trên/output ở dưới. PNG giảm width 3765 → 3295 px (~12.5%).
- Đồng bộ [builder](diagrams/12-context/build_context_diagram.py),
  [draw.io](diagrams/12-context/System-Context-Diagram.drawio),
  [PNG](diagrams/12-context/System-Context-Diagram-main-2.drawio.png) và
  [quy tắc](diagrams/12-context/rule.md); chỉ đổi geometry, không đổi BRD/PRD/UC.
- Validation: xem PNG không cắt nhãn; 52 cạnh/nhãn và 75 mã nguồn còn đủ;
  validator 0 errors, 23 through-vertex warnings trên tab cũ,
  0 crossings/overlaps; `git diff --check` sạch.

## 2026-11-02 — Tách input/output theo trên/dưới

- Sắp lại luồng trên cả tám actor: input gửi vào hệ thống ở trên,
  output hệ thống trả về ở dưới, không xen kẽ. Thêm khoảng đệm giữa hai nhóm.
  Researcher: 8 input cạnh trên, 10 output cạnh phải và 9 output cạnh dưới.
  Giữ nguyên 52 luồng, nội dung, nhãn native và hướng mũi tên.
- Đồng bộ [builder](diagrams/12-context/build_context_diagram.py),
  [draw.io](diagrams/12-context/System-Context-Diagram.drawio),
  [PNG](diagrams/12-context/System-Context-Diagram-main-2.drawio.png) và
  [quy tắc](diagrams/12-context/rule.md); không đổi BRD/PRD/UC.
- Validation: xem PNG kiểm tra nhóm chiều trên/dưới; đủ 52 cạnh/nhãn và
  75 chức năng nguồn; thứ tự input trước output đúng trên tám actor.
  Validator 0 errors, 23 cảnh báo through-vertex trên tab cũ,
  0 crossings/overlaps; `git diff --check` sạch.

## 2026-11-02 — Kéo cụm dưới phải lên sát hơn

- Kéo Platform Admin lên 260 px, AI/LLM Provider 280 px và Local Node
  310 px, giữ vị trí so le theo chiều ngang và nguyên 52 luồng/nhãn native.
  Chỉ đổi bố cục, không đổi BRD/PRD/UC.
- Đồng bộ [builder](diagrams/12-context/build_context_diagram.py),
  [draw.io](diagrams/12-context/System-Context-Diagram.drawio),
  [PNG](diagrams/12-context/System-Context-Diagram-main-2.drawio.png) và
  [quy tắc](diagrams/12-context/rule.md).
- Validation: xem PNG cụm dưới đã sát hơn; validator 0 errors,
  23 cảnh báo through-vertex trên tab cũ, 0 crossings/overlaps;
  `git diff --check` sạch.

## 2026-11-02 — Chuyển AI/LLM Provider và Local Node sang phải

- Theo yêu cầu, chuyển hai ô từ dưới trái sang khoảng trống dưới phải,
  đặt so le. Chuyển cổng sang cạnh trái, sắp lại hành lang dọc và nhãn native;
  giữ nguyên nội dung, chiều và số lượng 52 luồng.
- Đồng bộ [builder](diagrams/12-context/build_context_diagram.py),
  [draw.io](diagrams/12-context/System-Context-Diagram.drawio),
  [PNG](diagrams/12-context/System-Context-Diagram-main-2.drawio.png) và
  [quy tắc](diagrams/12-context/rule.md). Không đổi BRD/PRD/UC.
- Validation: kiểm tra PNG hai ô đã ở bên phải, không cắt nhau;
  validator 0 errors, 23 through-vertex warnings trên tab cũ,
  0 crossings/overlaps; endpoint/nhãn và ánh xạ 75 chức năng còn đủ,
  ba tab khác giữ nguyên; `git diff --check` sạch.

## 2026-11-02 — Làm lại context theo mẫu nối vào ellipse và bố cục so le

- Theo ảnh tham chiếu thứ hai của người dùng, làm lại bố cục tab `main-2`:
  ellipse 800 × 650 px ở giữa; PM/Reviewer phía trên; AI Provider và Local
  Node lệch dưới trái; Literature/Data và Admin bên phải lệch vị trí.
  Không còn xếp tất cả dịch vụ cùng một cột.
- Đổi sang đoạn ngang có nhãn và gấp vuông gần ellipse như mẫu, đầu classic
  tô đen. Researcher giữ ba cạnh; các ô khác nối từ cạnh hướng vào hệ thống.
  Giữ 52 luồng, nhãn native và ánh xạ 75 chức năng nguồn; không đổi BRD/PRD/UC.
- Đồng bộ [builder](diagrams/12-context/build_context_diagram.py),
  [draw.io](diagrams/12-context/System-Context-Diagram.drawio),
  [PNG](diagrams/12-context/System-Context-Diagram-main-2.drawio.png) và
  [quy tắc](diagrams/12-context/rule.md).
- Validation: xem PNG đối chiếu ảnh mẫu và vị trí actor so le; validator
  0 errors, 23 through-vertex warnings trên các tab cũ, 0 crossings/overlaps;
  52 cạnh đủ endpoint/nhãn, 75 mã nguồn đầy đủ, ba tab khác không đổi;
  `git diff --check` sạch.

## 2026-11-02 — Lấp khoảng trống giữa và thống nhất cách đi dây

- Dịch hình tròn sang trái 250 px, kéo Researcher lên 210 px và các cụm
  dịch vụ lên 200 px. Cổng đơn trên/dưới đặt sát cạnh hướng vào hệ thống
  (35 px), dùng chung cách đi dây gấp vuông và đầu mũi tên đặc với Researcher.
  Gỡ ghi chú kỹ thuật khỏi mặt ảnh; giữ nguồn/ánh xạ trong metadata.
  Ảnh scale 1 giảm từ 3195 × 1542 xuống 2945 × 1218 px.
- Giữ nguyên 52 luồng và ý nghĩa nghiệp vụ; đồng bộ
  [builder](diagrams/12-context/build_context_diagram.py),
  [draw.io](diagrams/12-context/System-Context-Diagram.drawio),
  [PNG](diagrams/12-context/System-Context-Diagram-main-2.drawio.png) và
  [quy tắc](diagrams/12-context/rule.md). Không thay BRD/PRD/UC.
- Validation: kiểm tra ảnh, nhãn native/endpoint đầy đủ, ánh xạ 75 chức năng,
  ba tab khác không đổi; validator 0 errors, 23 through-vertex warnings,
  0 crossings/overlaps; `git diff --check` sạch.

## 2026-11-02 — Thu gọn và chia cổng cho các actor còn lại

- Project Manager dùng cạnh trên/phải/dưới; Reviewer dùng trên/trái/dưới.
  Các dịch vụ hai luồng dùng cạnh trên/dưới; Local Node dùng ba cạnh.
  Thu chiều rộng hộp từ 320 xuống 280 px, giảm chiều cao phù hợp số luồng;
  dịch cột bên phải vào 200 px. Ảnh scale 1 còn 3195 × 1542 px.
- Giữ 52 luồng, nhãn native, hình tròn và toàn bộ ý nghĩa nghiệp vụ.
  Đồng bộ [builder](diagrams/12-context/build_context_diagram.py),
  [draw.io](diagrams/12-context/System-Context-Diagram.drawio),
  [PNG](diagrams/12-context/System-Context-Diagram-main-2.drawio.png) và
  [quy tắc](diagrams/12-context/rule.md). Không đổi BRD/PRD/UC.
- Validation: kiểm tra ảnh, phân bố cổng đủ tám actor, endpoint/nhãn hợp lệ,
  ánh xạ đủ 75 chức năng, ba tab khác không đổi. Validator 0 errors,
  23 through-vertex warnings, 0 crossings/overlaps; `git diff --check` sạch.

## 2026-11-02 — Chia cổng Researcher sang ba cạnh, cân lại bố cục

- Chia 27 luồng Researcher sang cạnh trên/phải/dưới, mỗi cạnh 9 luồng;
  bỏ bó dây dồn ở một cạnh. Ô Researcher cao 260 px; các nhánh xếp lồng
  theo thứ tự port. Giữ nhãn native giữa đoạn ngang, nội dung và chiều luồng.
- Kéo các ô dịch vụ bên phải gần nhau, ảnh scale 1 giảm chiều cao từ 1788
  xuống 1542 px (khoảng 14%), chiều rộng giữ 3435 px.
- Đồng bộ [builder](diagrams/12-context/build_context_diagram.py),
  [draw.io](diagrams/12-context/System-Context-Diagram.drawio),
  [PNG](diagrams/12-context/System-Context-Diagram-main-2.drawio.png) và
  [quy tắc](diagrams/12-context/rule.md). Không thay BRD/PRD/UC.
- Validation: kiểm tra ảnh cả trang; đủ 52 nhãn native và endpoint hợp lệ,
  75 chức năng nguồn vẫn được ánh xạ, ba tab khác giữ nguyên.
  Validator 0 errors, 23 through-vertex warnings, 0 crossings/overlaps;
  `git diff --check` sạch.

## 2026-11-02 — Gắn nhãn native giữa đường mũi tên

- Chuyển cả 52 nhãn từ text box rời sang `mxCell.value` của edge; tính
  `mxGeometry.x` relative để chữ nằm giữa đoạn ngang của chính đường nối.
  Nhãn đi cùng edge khi chỉnh sửa trong draw.io; nền trắng chỉ vừa chữ.
  Metadata nguồn được chuyển lên edge, giữ nguyên luồng và bố cục.
- Đồng bộ [builder](diagrams/12-context/build_context_diagram.py),
  [draw.io](diagrams/12-context/System-Context-Diagram.drawio),
  [PNG](diagrams/12-context/System-Context-Diagram-main-2.drawio.png) và
  [quy tắc](diagrams/12-context/rule.md). Không thay nội dung nghiệp vụ.
- Validation: kiểm tra PNG chữ nằm trên đường; cả 52 edge đều có nhãn,
  không còn vertex nhãn rời, giữ ánh xạ 75 chức năng nguồn.
  Validator 0 errors, 23 through-vertex warnings, 0 crossings/overlaps;
  `git diff --check` sạch.

## 2026-11-02 — Researcher tập trung vào nghiệp vụ nghiên cứu

- Bỏ account/project access, bình luận và thông báo khỏi context view;
  login tiếp tục không hiển thị. Không có luồng update profile để loại thêm.
  Giữ nguyên requirement nguồn; cấu hình loại khỏi view nằm trong
  `display_excluded_source_ids` của [snapshot](diagrams/12-context/functional_scope.json).
- Gom thêm quản lý dữ liệu/nguồn/version; tiến độ/kết thúc run; DatasetSnapshot
  và khuyến nghị; giả thuyết và evidence links; AnalysisPlan và design validation.
  Researcher giảm từ 36 xuống 27 mũi tên. Toàn trang còn 43 luồng chức năng
  bao phủ 75 chức năng nguồn và 9 trao đổi hỗ trợ.
- Đồng bộ [builder](diagrams/12-context/build_context_diagram.py),
  [draw.io](diagrams/12-context/System-Context-Diagram.drawio),
  [PNG](diagrams/12-context/System-Context-Diagram-main-2.drawio.png) và
  [quy tắc](diagrams/12-context/rule.md). Không thay BRD/PRD/UC vì chỉ lọc view.
- Validation: kiểm tra ảnh; ánh xạ đúng 75 chức năng còn trong phạm vi,
  52 cạnh có endpoint hợp lệ, không có nhãn access/comments/notifications;
  ba tab khác giữ nguyên. Validator 0 errors, 23 through-vertex warnings,
  0 crossings/overlaps; `git diff --check` sạch.

## 2026-11-02 — Làm rõ đường nối và đầu mũi tên context

- Bỏ nền trắng rộng của nhãn, đặt chữ phía trên dây cách 3 px để đường
  không bị đứt. Tăng nét lên 1.6 px và dùng đầu mũi tên block đen cỡ 10;
  giãn cạnh nối Researcher lên 320 px. Giữ 52 luồng gom và 9 trao đổi hỗ trợ.
- Đồng bộ [builder](diagrams/12-context/build_context_diagram.py),
  [draw.io](diagrams/12-context/System-Context-Diagram.drawio),
  [PNG](diagrams/12-context/System-Context-Diagram-main-2.drawio.png) và
  [quy tắc](diagrams/12-context/rule.md). Chỉ đổi trình bày, không đổi BRD/PRD/UC.
- Validation: kiểm tra PNG thấy đường nối liền và chiều mũi tên rõ;
  validator 0 errors, 23 through-vertex warnings, 0 crossings/overlaps;
  61 endpoint hợp lệ, ánh xạ 80 chức năng được giữ; `git diff --check` sạch.

## 2026-11-02 — Gom luồng context, giảm khoảng cách và ẩn mã FE

- Gom các thao tác cùng đối tượng, actor và chiều trao đổi thành `Manage …`
  hoặc một nhóm kết quả chung: 80 chức năng nguồn còn 52 luồng nghiệp vụ;
  giữ 9 trao đổi hỗ trợ và các quyết định lock/approval/export riêng.
- Bỏ mã FE trên mặt sơ đồ, giữ ánh xạ đầy đủ trong metadata; thêm
  `compact_flows` trong [snapshot](diagrams/12-context/functional_scope.json).
  Đồng bộ [builder](diagrams/12-context/build_context_diagram.py),
  [draw.io](diagrams/12-context/System-Context-Diagram.drawio),
  [PNG](diagrams/12-context/System-Context-Diagram-main-2.drawio.png) và
  [quy tắc](diagrams/12-context/rule.md).
- Khoảng cách dòng từ 42 xuống 28 px; hình tròn 500 × 500 px, vẫn nằm trên.
  Chỉ đổi cách trình bày, không thay requirement; không sửa BRD/PRD/UC.
- Validation: kiểm tra PNG; ánh xạ đủ 80 mã nguồn đúng một lần, không có
  login hoặc mã FE trên nhãn; ba tab khác giữ nguyên. Validator: 0 errors,
  84 through-vertex warnings (nhãn trên đường và tab cũ), 0 crossings/overlaps;
  `git diff --check` sạch.

## 2026-11-01 — Bố cục context theo ảnh mẫu, vòng tròn nhỏ phía trên

- Sửa [builder](diagrams/12-context/build_context_diagram.py) và tab `main-2`
  trong [draw.io](diagrams/12-context/System-Context-Diagram.drawio):
  vòng tròn 650 × 650 px phía trên, mũi tên Researcher đi vòng xuống dưới
  và rẽ dọc vào nửa dưới vòng tròn. Các dịch vụ ngoài xếp bên phải.
  Giữ 80 luồng FE và 9 trao đổi hỗ trợ, tiếp tục bỏ login.
- Đồng bộ [quy tắc](diagrams/12-context/rule.md) và xuất lại
  [PNG](diagrams/12-context/System-Context-Diagram-main-2.drawio.png).
  Kích thước ảnh giảm từ 6989 × 3859 xuống 3835 × 3326 px ở scale 1.
  Không thay nội dung requirement hoặc ba tab khác.
- Validation: xem PNG đối chiếu ảnh mẫu; XML đủ 89 luồng, endpoint hợp lệ,
  không còn login; validator 0 errors, 112 through-vertex warnings (nhãn rời
  trên mũi tên và tab cũ), 0 crossings/overlaps; `git diff --check` sạch.

## 2026-11-01 — Cân lại ellipse context, bỏ login

- Bỏ luồng `FE-01.1` (login) khỏi tab `main-2` theo yêu cầu; snapshot nguồn
  vẫn giữ nguyên 81 chức năng để truy xuất. Còn 80 luồng FE và 9 trao đổi hỗ trợ.
- Đổi ellipse trung tâm thành hình tròn (width = height), giảm khoảng cách
  hàng từ 52 xuống 42 px, mở rộng cạnh kết nối Researcher để bớt dồn đường.
  Đồng bộ [builder](diagrams/12-context/build_context_diagram.py),
  [draw.io](diagrams/12-context/System-Context-Diagram.drawio),
  [PNG](diagrams/12-context/System-Context-Diagram-main-2.drawio.png) và
  [quy tắc](diagrams/12-context/rule.md). Không thay requirement nghiệp vụ.
- Validation: kiểm tra ảnh export; không còn login, ellipse cân đối.
  Validator: 0 errors, 112 through-vertex warnings (nhãn trên đường và tab cũ),
  0 crossings, 0 overlaps; `git diff --check` sạch.

## 2026-11-01 — Mở rộng mũi tên context từ Report7 I, II

- Sửa trực tiếp tab `main-2` trong
  [System-Context-Diagram.drawio](diagrams/12-context/System-Context-Diagram.drawio):
  một ellipse hệ thống trung tâm, tám đầu mối tương tác theo hình người dùng;
  81 luồng có mã FE bao phủ 19 nhóm chức năng, thêm 9 trao đổi hỗ trợ.
  Tăng canvas/khoảng cách để nhãn đọc được khi zoom. Gỡ tab thẻ module.
- [Nguồn và ánh xạ](diagrams/12-context/functional_scope.json) giữ nguyên văn
  81 chức năng từ Report7 I §6.1 và WBS đối chiếu II §1.1;
  [builder](diagrams/12-context/build_context_diagram.py) chỉ sửa `main-2`;
  [quy tắc](diagrams/12-context/rule.md) ghi rõ phạm vi và ký pháp.
  Không sửa BRD/PRD/Use Case Spec vì không đổi requirement.
- Xuất lại [PNG](diagrams/12-context/System-Context-Diagram-main-2.drawio.png)
  bằng draw.io CLI và kiểm tra trực quan. Đối chiếu đủ 81 mã và nguyên văn
  nguồn, kiểm tra ba tab khác không đổi, XML/reference và `git diff --check`.
  Validator: 0 errors, 127 cảnh báo through-vertex, 0 crossings/overlaps.
  Cảnh báo gồm nhãn rời đặt trên chính mũi tên và tab cũ;
  phân biệt các cảnh báo này với kiểm tra ảnh thực tế.

## 2026-10-30 — Slide Review 2

- 2026-10-31: Sửa icon node Dokploy trong
  [`diagrams/04-system-overview/System-Architecture-Diagram.drawio`](diagrams/04-system-overview/System-Architecture-Diagram.drawio):
  node này trước đó dùng nhầm logo Docker. Thay bằng logo chính thức của Dokploy
  (dokploy.com/icon.svg), tô màu `#111827` cho đọc được trên nền thẻ trắng và
  thêm `<title>Dokploy</title>` theo cách các icon khác trong file đang làm.
  Logo nhúng inline dạng data URI trong chính file `.drawio`, không có file ảnh
  rời. Regenerate `System-Architecture-Diagram.png` bằng draw.io CLI (`-x -f png
  -s 2`).
  Validation: xem lại vùng Delivery pipeline trong PNG, icon hiển thị đúng.

- 2026-10-31: Bỏ cột MoSCoW khỏi bảng trang Main features 2/2, chia lại độ rộng
  ba cột còn lại cho kín khổ. Thông tin ngoài phạm vi MVP vẫn giữ ở dòng cuối và
  ở dòng ghi chú dưới bảng.
  File: `docs/slides/build_review2_slides.js`,
  `docs/slides/FA26SE115_Review2.pptx`.
  Validation: `validate.py` PASSED, render PDF kiểm tra trang 12 bằng mắt.

- 2026-10-31: Làm lại trang Proposed solution cho dễ đọc khi thuyết trình: mỗi
  stage kèm nghĩa tiếng Việt (hiểu dữ liệu, đặt giả thuyết, lập kế hoạch, chạy
  phân tích, viết bài) và có mũi tên nối; bỏ đánh số ở bốn thẻ ràng buộc để
  không lẫn với số stage; thay nhãn "Dossier: duyệt rồi mới được export" bằng
  câu đầy đủ; đưa Row, Lock/envelope/unseal, Local Node, verdict xuống speaker
  notes; rút tiêu đề còn một dòng. Nội dung nghiệp vụ không đổi.
  File: `docs/slides/build_review2_slides.js`,
  `docs/slides/FA26SE115_Review2.pptx`.
  Validation: `validate.py` PASSED, render PDF kiểm tra trang 5 bằng mắt.

- 2026-10-31: Chỉnh văn trên slide theo bộ quy tắc humanizer
  (github.com/blader/humanizer): bỏ câu mở đầu đếm số ý ("Ba chuyện lặp đi lặp
  lại:") ở trang Problem, tách thành ba câu nêu thẳng sự việc; bỏ lặp "không ai"
  trong ý 1; sửa câu callout trang Proposed solution về cấu trúc tiếng Việt
  tự nhiên ("Không hệ nào trong năm hệ thống đã khảo sát có đủ cả..."). Nội dung
  nghiệp vụ không đổi, chỉ đổi cách diễn đạt.
  File: `docs/slides/build_review2_slides.js`,
  `docs/slides/FA26SE115_Review2.pptx`.
  Validation: `validate.py` PASSED, đối chiếu lại chữ trang 3 bằng
  `slide_text.py`.

- 2026-10-31: Viết lại chữ trên hai trang Problem và Context bằng ngôn ngữ đời
  thường, bỏ mọi mã tài liệu (BRD, BP-01…BP-16) và thuật ngữ nội bộ khỏi mặt
  slide; phần ánh xạ sang mã BP, Lock/envelope, Local Node, Dossier chuyển hết
  vào speaker notes để trả lời khi hội đồng hỏi.
  Validation: `validate.py` PASSED, render PDF kiểm tra trang 3 và 4 bằng mắt.

- 2026-10-31: Rút gọn hai trang Problem và Context về dạng danh sách ba ý đánh
  số (theo mẫu slide tham chiếu), thay cho lưới card và hàng
  Input–Process–Output–Control. Nội dung lấy từ
  [`report/00-front-and-I-introduction.md`](report/00-front-and-I-introduction.md)
  §1.3, §2, §3.6, §4, §5. Thêm helper `numbered()` trong builder.
  Validation: `validate.py` PASSED, render PDF kiểm tra trang 3 và 4 bằng mắt.

- 2026-10-31: Cập nhật phiếu đăng ký thành
  `docs/1.2/register/FA26SE115_Phieu-dang-ky_v1.3.docx` cho khớp thiết kế hiện
  hành; bản v1.2 giữ nguyên làm baseline. Thay đổi: mục b bổ sung năm stage và
  hand-off object, Literature Base, Lock–envelope–unseal, claim ceiling, Local
  Node với release gate, Dossier và approval trước export; cấu trúc dữ liệu rút
  từ 5 xuống 4 loại, Type 5 chuyển sang mục ngoài phạm vi (EX-01, EX-08);
  mục c đổi vai trò theo Report I §1.3 (Platform Admin, Project Manager,
  Researcher, Reviewer, AI PI và personas); mục d bổ sung NFR về data
  residency, run luôn kết thúc, truy vết số liệu và trích dẫn; mục e, f cập
  nhật theo task family `binary`/`multiclass`/`regression`/`rare-event`;
  RQ3 bỏ so sánh với single-prompt LLM baseline vì trái EX-09; mục 4 ghi lại
  phạm vi, exclusion và quan hệ với baseline (workstream R4–R7 của Report II).
  Validation: `validate.py --original` PASSED, render PDF 7 trang kiểm tra bằng
  mắt. Không sửa `report/*.md`.

- 2026-10-31: Bỏ callout cuối trang Problems (phần diễn giải ngoài phạm vi đặc
  tả vấn đề) và bỏ hẳn trang "Data design · Conceptual ERD" theo yêu cầu của
  người dùng. Deck còn 19 slide; section "Workflow và demo" được khai báo lại
  tại trang Demo workflows vì khai báo cũ nằm trong khối đã xoá.
  Validation: `validate.py` PASSED, render PDF kiểm tra trang 3 và các trang
  sau vị trí xoá.

- 2026-10-31: Viết lại nội dung hai trang Problems và Context theo Report I
  ([`report/00-front-and-I-introduction.md`](report/00-front-and-I-introduction.md)
  §2 Product Background, §3.6 Comparison and Research Gap, §4 Business
  Opportunity) vì bản cũ viết tắt tới mức không hiểu được. Problems: mỗi ô nêu
  đủ hiện tượng và hệ quả thay vì nhãn cụt; callout nói rõ bốn nhóm rút từ 16
  business problem BP-01…BP-16. Context: ba cột đổi thành "Việc cần làm / Chỗ
  dễ sai / Khoảng trống của công cụ hiện có", khoảng trống mô tả theo bảng so
  sánh §3.6; hàng Input–Process–Output–Control viết thành câu đủ nghĩa và có
  nhãn dẫn. Speaker notes bổ sung nguồn và các BP chưa lên slide.
  Validation: `validate.py` PASSED, render PDF kiểm tra trang 3 và 4 bằng mắt.

- 2026-10-31: Slide bìa — vẽ lại panel "Pipeline 5 stage": spine dọc nối năm
  badge số, mỗi stage kèm hand-off object (DatasetSnapshot, HypothesisSet,
  AnalysisPlan + Lock, EvidenceBundle, PaperPack). Thanh cuối nói rõ ràng buộc
  phát hành thay vì chỉ gắn nhãn: "Dossier chốt kết quả của run / duyệt xong
  mới xuất ra ngoài project" (FE-14, BP-16, SM-15, ADR-12), có mũi tên cam từ
  stage `paper` xuống thanh gate để thể hiện pipeline kết thúc ở Dossier. Bỏ chip "Phiếu
  đăng ký baseline v1.x" ở hàng mã đề tài. Panel dựng bằng shape gốc của
  pptxgenjs nên sửa trực tiếp được trong PowerPoint; bản thử bằng ảnh PNG
  (`pipeline-panel.png` và script sinh ảnh) đã bỏ để không giữ artifact phẳng.
  Validation: `validate.py` PASSED, render PDF và kiểm tra trang bìa bằng mắt.

- 2026-10-31: Đổi vị trí hai logo trên header mọi slide: lockup sản phẩm
  (logo hệ thống + tên "OpenAI Scientist") chuyển sang mép trái, logo FPT
  University chuyển sang mép phải. Sửa trong `chrome()` của
  `docs/slides/build_review2_slides.js`,
  build lại `docs/slides/FA26SE115_Review2.pptx`.
  Validation: `validate.py` PASSED, render PDF và kiểm tra trang 2 bằng mắt
  (không đè vào eyebrow hay hoạ tiết góc).

- 2026-10-31: Thay infinity mark ở góc phải bằng lockup sản phẩm: logo hệ thống
  cộng tên "OpenAI Scientist". Logo render từ
  `ai-research-platform-fe/public/brand/logo-mark.svg` của repo sản phẩm ra
  `docs/slides/assets/product-mark.png`. Validation: `validate.py` PASSED,
  render PDF kiểm tra bằng mắt.

- 2026-10-31: Theo quyết định của người dùng, bỏ bốn trang Logical ERD, State
  machines và Business workflows 1/2, 2/2 (diagram dọc, chữ quá nhỏ khi chiếu).
  Deck còn 20 slide; trang Agenda cập nhật theo. Lưu ý: guide §7.1 dòng 11–12,
  13 và 14–15 vẫn liệt kê các mục này, hiện chỉ còn Conceptual ERD đại diện cho
  Data Design. Asset `docs/slides/assets/activity/` giữ lại để dùng khi cần.
  Validation: `validate.py` PASSED, render PDF 20/20 slide.

- 2026-10-31: Trang Technology bổ sung thư viện front-end thực tế đọc từ
  `package.json` của repo sản phẩm (shadcn/ui, Radix UI, TanStack Query, Redux
  Toolkit, Zustand, React Hook Form, Zod, Axios) và nhóm hạ tầng · DevOps
  (Traefik, Dokploy, Docker Hub, GitHub, GitHub Actions, Vitest, Biome, Husky,
  Resend, Google sign-in). Logo Google thay bằng bản chính thống bốn màu;
  `docs/slides/assets/tech/` còn 28 file. Validation: `validate.py` PASSED,
  render PDF kiểm tra bằng mắt.

- 2026-10-31: Trang Technology đổi từ bảng chữ sang lưới hạng mục và logo công
  nghệ, theo mẫu người dùng cung cấp: sáu hàng Front-end, Back-end, Database ·
  storage, AI · literature, DevOps · dịch vụ, Môi trường. Logo dựng từ gói
  `simple-icons` ra `docs/slides/assets/tech/` (19 file); OpenAI, Dokploy và
  Crossref không có trong gói nên để nhãn chữ. Danh sách công nghệ lấy theo
  `diagrams/04-system-overview/System-Architecture-Diagram.png`. Validation:
  `validate.py` PASSED, render PDF kiểm tra bằng mắt.

- 2026-10-31: Hai trang Main features bỏ cột ID mã FE, thay bằng cột Mô tả; mã
  FE vẫn giữ trong BRD/PRD và speaker notes. File:
  `docs/slides/build_review2_slides.js`, `docs/slides/FA26SE115_Review2.pptx`.
  Validation: `validate.py` PASSED, render PDF kiểm tra bằng mắt.

- 2026-10-31: Bỏ hai trang actor AI PI và Persona (là engine và cơ chế bên
  trong, không phải main actor); còn bốn main actor. Hai trang Business
  workflows chuyển sang Activity Diagram có swimlane, export từ
  `diagrams/11-optional/AI-Research-Experimentation-Platform-Activity-Main-Flows.drawio`
  (trang Research Setup và Experiment Execution & Validation) ra
  `docs/slides/assets/activity/`; bản export rút chiều cao lane thừa, file
  diagram nguồn giữ nguyên. Deck còn 24 slide. Validation: `validate.py`
  PASSED, render PDF kiểm tra bằng mắt.

- 2026-10-31: Thêm bộ icon dựng từ react-icons (Feather) sang PNG tại
  `docs/slides/assets/icons/`: sáu icon cho sáu trang main actor và bốn icon cho
  hàng Input · Process · Output · Control ở trang Context. Script dựng icon nằm
  trong scratchpad phiên làm việc, không thêm vào repo. Validation:
  `validate.py` PASSED, render PDF kiểm tra bằng mắt.

- 2026-10-31: Thêm trang Agenda (slide 2). Trang Context đổi từ context diagram
  sang bối cảnh sản phẩm lấy từ Report I §2 Product Background và §4 Business
  Opportunity. Trang Main actors tách thành sáu trang, mỗi actor một trang theo
  mẫu người dùng cung cấp. Deck từ 20 lên 26 slide. File:
  `docs/slides/build_review2_slides.js`, `docs/slides/FA26SE115_Review2.pptx`;
  nguồn `report/00-front-and-I-introduction.md`. Validation: `validate.py`
  PASSED, render PDF kiểm tra bằng mắt.

- 2026-10-31: Bốn slide diagram (Context, System architecture, Logical ERD,
  State machines) chuyển sang bố cục chỉ tiêu đề và sơ đồ, theo mẫu người dùng
  cung cấp. Bỏ cột chú thích bên phải, phóng to sơ đồ và căn giữa khung nội
  dung; toàn bộ phần giải thích chuyển vào speaker notes. File:
  `docs/slides/build_review2_slides.js`, `docs/slides/FA26SE115_Review2.pptx`.
  Validation: `scripts/office/validate.py` PASSED, render PDF kiểm tra bằng mắt
  20/20 slide.

- Thêm bộ slide Review 2 FA26SE115_Review2.pptx (`docs/slides/FA26SE115_Review2.pptx`) (20 slide) theo đúng bảng mục 7.1 của hướng dẫn chuẩn bị Review (`docs/example/Capstone_Huong-dan-chuan-bi-Review-va-Hoi-dong_v1.3.pdf`): Title, Problem, Context, Proposed Solutions, Scope updates after Review 1, Main Actors, Main Features (2 slide), System Architecture, Technology, Data Design (Conceptual ERD và Logical ERD), State Machines, Business Workflows (2 slide), Demo Workflows for Committee 1.1, Progress & Team Contribution, Risks & Open Issues, Plan to Week 14, Thank you · Q&A. Kèm builder (`docs/slides/build_review2_slides.js`) để tái tạo slide từ nguồn.
- Nội dung lấy từ [Report I](report/00-front-and-I-introduction.md), [Report II](report/02-project-management-plan.md), [Report III](report/03-software-requirements-specification.md), [Report IV](report/04-software-design-document.md), [Report V](report/05-software-testing-documentation.md) và diagram đã có ([system architecture](diagrams/04-system-overview/System-Architecture-Diagram.png), [context](diagrams/12-context/System-Context-Diagram-main-2.drawio.png), [database](diagrams/06-database/Database-Diagram.png), [state machine](diagrams/09-state-machine/04-Research-Run-Orchestration.png)). Slide chỉ trình bày lại nội dung đã có, không đặt requirement hoặc rule mới, nên không sửa BRD/PRD/Use Case Spec.
- Danh sách Demo Workflows (WF-01..WF-05) và người demo là **đề xuất**, còn chờ leader chốt theo [review2-gaps.md](review2-gaps.md); ba câu hỏi mở cho GV phản biện (staging vs production, re-baseline 240 person-days, danh sách workflow) được ghi thẳng trên slide 10, 16 và 19.
- Dựng lại toàn bộ slide theo style của Review 1 - Capstone.pptx (`docs/example/Review%201%20-%20Capstone.pptx`): khổ 20″×11.25″, font Be Vietnam / Be Vietnam Ultra-Bold, bảng màu trung tính kèm accent cam, card bo góc, eyebrow in hoa + tiêu đề 42pt, logo FPT University và infinity mark cùng hoa văn góc trên mọi slide. Asset lấy từ chính file Review 1 và lưu tại `docs/slides/assets/`.
- Ngôn ngữ theo đúng Review 1: eyebrow và tiêu đề slide bằng tiếng Anh, nội dung bằng tiếng Việt, thuật ngữ kỹ thuật (hand-off object, Lock, envelope, with_gaps, FE-xx, WF-xx) giữ nguyên tiếng Anh. Cấu trúc 21 slide, các con số và các điểm còn mở không đổi.
- Bản dựng lại không thêm requirement, rule hay dữ liệu mới nên không sửa BRD/PRD/Use Case Spec.
- Gọn lại đúng yêu cầu bảng 7.1: bỏ slide Testing & quality (bảng không có mục này), Problem rút còn bốn vấn đề cốt lõi mỗi vấn đề một dòng kèm mã BP, hai slide Data Design đổi thành Conceptual ERD và Logical ERD, và bỏ các khối card bổ trợ ở slide Scope updates, Main Features 2/2, Business Workflows 2/2, Demo Workflows, Progress và Risks để mỗi slide chỉ còn đúng nội dung bảng yêu cầu. Tổng còn 20 slide.
- Viết lại nội dung theo hướng slide thuyết trình: mỗi slide chỉ giữ ý chốt, chữ cỡ lớn (tiêu đề 42pt, heading card 23–27pt, nội dung 17–20pt, bảng 18–19pt), bỏ câu dài và đoạn giải thích. Toàn bộ chi tiết (mã BP/FR/ADR, chuỗi bước workflow, danh sách entity planned, phân công RACI, mốc tuần) chuyển vào speaker notes của từng slide để người thuyết trình nói, không hiển thị trên màn chiếu.
- Rà ngôn ngữ slide và speaker notes bằng bộ pattern của skill [humanizer](https://github.com/blader/humanizer) (dựa trên Wikipedia "Signs of AI writing"): bỏ em dash dùng làm liên từ ở 20 vị trí, thay bằng dấu hai chấm, chấm phẩy hoặc ngoặc đơn; bỏ cấu trúc not-X-but-Y ("không bằng quy ước làm việc", "không phải gọi API", "sinh tự động, không vẽ tay"); bỏ câu phản bác không có đối tượng ("không giấu"); thay chuỗi mũi tên trang trí bằng câu thường. Lượt rà thứ hai sửa thêm: từ thổi phồng ("cốt lõi" thành "chính"), câu mất chủ ngữ ở ghi chú đóng góp, chú thích ảnh lặp lại tiêu đề card bên cạnh, con số "12 thực thể planned" không khớp danh sách liệt kê, và dòng Môi trường trong bảng Technology mâu thuẫn với callout về staging. Giữ nguyên mọi số liệu, mã ID và nội dung nghiệp vụ.
- Validation: `validate.py` đạt "All validations PASSED"; render toàn bộ 21 slide qua LibreOffice → PDF → ảnh và xem từng slide để kiểm tra tràn chữ, chồng lấn và lề; `slide_text.py` không còn placeholder text; sau khi đổi style đã render và xem lại toàn bộ slide, sửa các chỗ chữ tràn card và bảng bị dồn. Kiểm tra link changelog và `git diff --check`. Chưa commit/push.
## 2026-10-31 — Mở rộng luồng Activity theo tám nhóm

- Mở rộng từng tab trong [bộ editable](diagrams/10-activity/Activity-Diagrams.drawio) và tám PNG, đối chiếu [sequence flows](diagrams/08-sequence/sequence_flows.py); cập nhật [thuyết minh và phạm vi](diagrams/10-activity/Activity-Diagrams-design.md). Bổ sung bước và nhánh nghiệp vụ; AI PI chuyển sang quyết định tạm, Notifications sang điều kiện gửi thông báo. Không thay đổi requirement, BRD/PRD/Use Case Spec; sơ đồ không xác nhận runtime.
- Validation: validator draw.io strict 0 lỗi, 0 cảnh báo, score 0; xuất và xem tám PNG, kiểm tra cấu trúc và guard; `git diff --check`.

## 2026-10-31 — Activity Diagram theo tám nhóm Class

- Tạo [bộ editable tám tab](diagrams/10-activity/Activity-Diagrams.drawio), tám PNG và [thuyết minh phạm vi/nguồn](diagrams/10-activity/Activity-Diagrams-design.md); cập nhật [rule](diagrams/10-activity/rule.md) và [inventory](diagrams/README.md#10-activity). Mỗi nhóm chọn một luồng đại diện từ sequence; bộ này không thay thế năm main workflow Review 2. Không thay đổi requirement, BRD/PRD/Use Case Spec hoặc xác nhận runtime.
- Validation: kiểm tra tám tab, guard và kết nối, validator draw.io strict, xuất và xem tám PNG; `git diff --check`.

## 2026-10-31 — Chỉnh mẫu Activity Diagram theo góp ý

- Bỏ khung ngoài của [mẫu đăng nhập editable](diagrams/10-activity/Sign-In-With-Email-Code-example.drawio), đặt câu hỏi trong decision và ghi `[No]` / `[Yes]` trên hai nhánh; xuất lại [PNG](diagrams/10-activity/Sign-In-With-Email-Code-example.png) và đồng bộ [rule](diagrams/10-activity/rule.md). Đây là thay đổi trình bày, không thay đổi requirement hay BRD/PRD/Use Case Spec.
- Validation: validator draw.io strict, xuất và xem PNG, kiểm tra `git diff --check`.

## 2026-10-31 — Điều chỉnh rule Activity Diagram và ví dụ

- Cập nhật [rule](diagrams/10-activity/rule.md) theo hướng dẫn Visual Paradigm và draw.io: làm rõ decision/merge, fork/join, final, object flow và swimlane; giữ phạm vi main workflow Review 2. Thêm [ví dụ editable](diagrams/10-activity/Sign-In-With-Email-Code-example.drawio) và [PNG](diagrams/10-activity/Sign-In-With-Email-Code-example.png) dựa trên sequence và thuyết minh state hiện có. Đây là mẫu notation để duyệt, không thay đổi requirement hay xác nhận runtime; không cần sửa BRD/PRD/Use Case Spec.
- Validation: validator draw.io strict 0 lỗi, 0 cảnh báo, score 0; xuất và xem PNG; kiểm tra link mới và `git diff --check`. Activitylint main-flow không phù hợp ví dụ hai lane và hiểu thoi decision trống là merge; không coi kết quả đó là kiểm chứng ngữ nghĩa.

## 2026-10-31 — Giữ đúng tám state diagram chính

- Thu gọn [file editable](diagrams/09-state-machine/State-Machine-Diagrams.drawio), [builder](diagrams/09-state-machine/build_state_diagrams.py), [Mermaid](diagrams/09-state-machine/State-Machine-Diagrams-Mermaid.md), [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md), [rule](diagrams/09-state-machine/rule.md) và [inventory](diagrams/README.md#09-state-machine) về tám vòng đời chính. Bỏ bốn tab và PNG phụ cùng ảnh/diagram đăng nhập standalone; giữ mã và ghi chú lịch sử. Các link lịch sử đến ảnh đã bỏ được ghi lại dạng văn bản.
- Xuất tám PNG và cập nhật tám hình state tương ứng trong `C:/Users/ADMIN/Downloads/FA26SE115_Report7 (1).md`; mục Research Run chỉ còn hình Run. Không đổi BRD/PRD/Use Case Spec, vì thay đổi phạm vi trình bày. Các giới hạn về state khái niệm và khác biệt Project trong thuyết minh vẫn còn.
- Validation: tái tạo builder; validator draw.io 0 lỗi, 0 cảnh báo, score 0; xuất và xem tám ảnh; kiểm tra số tab, hình trong report, liên kết và `git diff --check`.

## 2026-10-31 — Chọn vòng đời chính cho tám nhóm State Diagram

- Cập nhật [builder](diagrams/09-state-machine/build_state_diagrams.py), [draw.io](diagrams/09-state-machine/State-Machine-Diagrams.drawio), [Mermaid](diagrams/09-state-machine/State-Machine-Diagrams-Mermaid.md), [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md) và [rule](diagrams/09-state-machine/rule.md): tám tab đầu lần lượt dùng Account, Project, Dataset, Run, Hand-off Object, Decision Item, in-app Notification và Monitoring Alert. Giữ Dossier, Email Code, Local Node pairing và notification email ở bốn tab riêng. Xuất PNG cho ba tab mới và ba tab được chuyển sang vị trí riêng.
- Cập nhật ảnh Account, Dataset, in-app Notification và bổ sung ảnh Run trong `C:/Users/ADMIN/Downloads/FA26SE115_Report7 (1).md`, giữ ảnh Dossier. Không đổi BRD/PRD/Use Case Spec: đây là cách trình bày vòng đời, không thay đổi requirement. Dataset available và unread/read là trạng thái khái niệm, không phải enum mới; Local Node và email retry vẫn là thiết kế dự kiến. Schema Project có status và archived_at khác với view lifecycle; chưa có quy tắc ánh xạ đầy đủ.
- Validation: chạy builder, validator draw.io score 0, xem PNG, kiểm tra ảnh nhúng và `git diff --check`; chưa xác nhận runtime.

## 2026-10-31 — Bổ sung sequence khớp nội dung report

- Đối chiếu Report7 mục III 3.7.1–3.7.3, III 3.8.2 và IV 3.6.2–3.6.4, 3.7.3. Bổ sung bốn tab và PNG trong [AI Principal Investigator](diagrams/08-sequence/06-ai-principal-investigator/Sequence-Diagrams-AI-Principal-Investigator.drawio) và [Notifications & Integrations](diagrams/08-sequence/07-notifications-integrations/Sequence-Diagrams-Notifications-Integrations.drawio); giữ các tab action policy, decision và inbox hiện hữu. Đồng bộ [flow source](diagrams/08-sequence/sequence_flows.py), [builder](diagrams/08-sequence/build_sequence_groups.py) và [inventory](diagrams/08-sequence/Sequence-Groups-design.md). Bốn ảnh được nhúng vào `C:/Users/ADMIN/Downloads/FA26SE115_Report7 (1).md` đúng caption; các bước nội bộ là đề xuất thiết kế, không xác nhận runtime. Không đổi BRD/PRD hoặc use case; report nêu mô tả màn hình tương ứng.
- Chưa giải quyết mâu thuẫn caption Pause/Resume/Stop/Abandon với FR-21/22 và mô hình state; không thêm hành vi chưa được thống nhất.
- Validation: tái tạo tám nhóm; validator hai file thay đổi 0 lỗi, 0 cảnh báo, score 0; xuất và xem bốn PNG; kiểm tra reference ảnh trong report và `git diff --check`.







## 2026-10-30 — Đồng bộ chỉnh sửa tay State Diagram

- Đồng bộ đường nối do người dùng chỉnh ở [Research Engines](diagrams/09-state-machine/05-Research-Engines.png) và [AI Principal Investigator](diagrams/09-state-machine/06-AI-Principal-Investigator.png) vào [builder](diagrams/09-state-machine/build_state_diagrams.py), xuất lại PNG từ [draw.io](diagrams/09-state-machine/State-Machine-Diagrams.drawio) hiện tại. Đây là điều chỉnh bố cục, không thay đổi requirement hoặc nội dung nghiệp vụ.
- Validation: validator strict 0 lỗi, 0 cảnh báo; chạy builder trong thư mục tạm và đối chiếu cell, style và geometry cả chín tab với file đã chỉnh; xem hai PNG; `git diff --check`.

## 2026-10-30 — Gom đường kết thúc AI Principal Investigator

- Bỏ các junction hiển thị trong [AI Principal Investigator](diagrams/09-state-machine/06-AI-Principal-Investigator.png); các transition hoàn tất dùng chung đường vẽ đến một final. Trong [draw.io](diagrams/09-state-machine/State-Machine-Diagrams.drawio), mỗi transition vẫn có source và target riêng. Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md) và [rule](diagrams/09-state-machine/rule.md); không thay đổi requirement.
- Validation: builder chạy thành công; validator strict 0 lỗi, 0 cảnh báo; đã xem PNG, kiểm tra tái tạo và `git diff --check`. Các đoạn đường trùng nhau là chủ ý để tạo đường chung.

## 2026-10-30 — Gom final của AI Principal Investigator

- Chuyển trạng thái Closed do huỷ run sang bên phải, gom các nhánh hoàn tất bằng junction tới một final trong [AI Principal Investigator](diagrams/09-state-machine/06-AI-Principal-Investigator.png). Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), [draw.io](diagrams/09-state-machine/State-Machine-Diagrams.drawio), [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md) và [rule](diagrams/09-state-machine/rule.md). Đây là thay đổi trình bày, không thay đổi requirement.
- Validation: builder, validator strict 0 lỗi 0 cảnh báo, xuất và xem PNG, kiểm tra tái tạo và `git diff --check`.

## 2026-10-30 — Giảm kích thước mũi tên State Diagram

- Giảm kích thước đầu mũi tên từ 10 xuống 7 trong [diagram chín tab](diagrams/09-state-machine/State-Machine-Diagrams.drawio) và diagram đăng nhập (đã loại khỏi bộ hiện hành); cập nhật builder và xuất lại PNG. Đây là thay đổi trình bày, không đổi requirement.
- Validation: chạy hai builder; validator strict 0 lỗi, 0 cảnh báo cho cả hai file; xuất PNG từng tab và xem Research Engines, AI PI; `git diff --check`.

## 2026-10-30 — Chạy lại builder State Diagram

- Theo yêu cầu chạy builder, tái tạo [State Machine Diagram](diagrams/09-state-machine/State-Machine-Diagrams.drawio), bản đăng nhập (đã loại khỏi bộ hiện hành), [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md) và PNG từ builder. Các chỉnh sửa thủ công chưa có trong builder không còn trong bản tái tạo; đã lưu bản trước khi chạy vào thư mục tạm. Không thay đổi requirement.
- Validation: hai builder chạy thành công; validator strict 0 lỗi, 0 cảnh báo cho hai draw.io; xuất và xem tổng quan chín PNG; `git diff --check`.

## 2026-10-30 — Đổi kiểu đầu mũi tên State Diagram

- Đổi transition sang đầu mũi tên mặc định có tô trong [diagram chín tab](diagrams/09-state-machine/State-Machine-Diagrams.drawio) và bản đăng nhập riêng (đã loại khỏi bộ hiện hành); xuất lại PNG và cập nhật kiểu trong builder cùng [rule](diagrams/09-state-machine/rule.md). Đây là thay đổi trình bày, không đổi requirement. Giữ nguyên chỉnh sửa thủ công hiện có; builder chưa đồng bộ các chỉnh sửa tay đó.
- Validation: so sánh XML xác nhận chỉ đổi thuộc tính kiểu đầu mũi tên; validator strict cho cả hai file 0 lỗi, 0 cảnh báo; xuất PNG và xem tab AI PI, Research Engines; `git diff --check`. Không chạy generator để tránh ghi đè chỉnh sửa tay.

## 2026-10-30 — Đồng bộ Mermaid vào tám tab Class Diagram

- Đối chiếu [tám khối Mermaid](diagrams/07-class/Class-Diagrams-Mermaid.md) với [diagram editable](diagrams/07-class/Class-Diagram-Authentication-Account.drawio); bổ sung năm composition User–AuthSession, Dataset–DatasetVersion, Run–StageRun, Dossier–Approval và Lock–Envelope vào [builder Authentication](diagrams/07-class/build_authentication_account.py) và [builder các nhóm](diagrams/07-class/class_diagram_pages.py). Project–ProjectSettings đã có sẵn; thoi đặc đặt phía toàn thể. Đồng bộ [thuyết minh](diagrams/07-class/Class-Diagrams-design.md), [Authentication](diagrams/07-class/Authentication-Account-design.md) và PNG bốn tab. Các composition bổ sung là lựa chọn thiết kế theo Mermaid, chưa xác nhận lifecycle khi xóa; không đổi requirement, BRD/PRD hay Use Case Spec.
- Validation: đối chiếu tám tab với Mermaid về 101 classifier, thành viên, 100 quan hệ, nhãn, multiplicity, loại và chiều; so sánh trước/sau chỉ năm style quan hệ đổi; Mermaid parse tám khối thành công, builder tái tạo byte-identical, validator 0 lỗi/0 cảnh báo, score 0; xuất và xem bốn PNG ảnh hưởng; `git diff --check`. Chưa xác nhận runtime hoặc in/chèn Word.





## 2026-10-30 — Thêm Mermaid cho State Diagram

- Thêm [Markdown Mermaid chín state diagram](diagrams/09-state-machine/State-Machine-Diagrams-Mermaid.md), dựa trên [draw.io](diagrams/09-state-machine/State-Machine-Diagrams.drawio) và liên kết tới [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md). Đây là định dạng trình bày bổ sung, không đổi requirement hoặc diagram gốc.
- Validation: Mermaid parse thành công cả chín khối; đối chiếu số transition từng tab với draw.io; kiểm tra `git diff --check`. Chưa kiểm tra ảnh render của từng Mermaid.

## 2026-10-30 — Tách mũi tên vào Stale

- Sắp xếp các transition vào Stale trong [Research Engines](diagrams/09-state-machine/05-Research-Engines.png) theo các hành lang vuông góc, tách điểm vào và nhãn. Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), [diagram editable](diagrams/09-state-machine/State-Machine-Diagrams.drawio) và [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md); không đổi state hay requirement.
- Validation: validator strict 0 lỗi, 0 cảnh báo; xuất và xem PNG; kiểm tra tái tạo và `git diff --check`.

## 2026-10-30 — Tách đường nối State Diagram

- Đi lại các transition trong [Research Run](diagrams/09-state-machine/04-Research-Run-Orchestration.png) và [Research Engines](diagrams/09-state-machine/05-Research-Engines.png), tách các nhánh hạn chờ/chi tiêu và nhánh từ Draft sang Stale; giữ nguyên sự kiện, state và điều kiện trong metadata. Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), [diagram editable](diagrams/09-state-machine/State-Machine-Diagrams.drawio) và [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md). Không thay đổi requirement.
- Validation: validator strict 0 lỗi, 0 cảnh báo; xuất và xem hai PNG, xem tổng quan chín tab; kiểm tra tái tạo và `git diff --check`.

## 2026-10-30 — Bỏ khung composite State Diagram

- Bỏ composite trong [Research Run](diagrams/09-state-machine/04-Research-Run-Orchestration.png) và [Research Engines](diagrams/09-state-machine/05-Research-Engines.png); thay transition kế thừa bằng transition riêng từ từng state tương ứng. Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), [diagram](diagrams/09-state-machine/State-Machine-Diagrams.drawio), [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md) và [rule](diagrams/09-state-machine/rule.md). Không đổi requirement.
- Validation: validator strict 0 lỗi, 0 cảnh báo; xuất và xem hai PNG, kiểm tra tái tạo và `git diff --check`.

## 2026-10-30 — Bố cục Class Diagram trên xuống

- Sắp lại cả tám tab trong [Class Diagram editable](diagrams/07-class/Class-Diagram-Authentication-Account.drawio): controller ở trên khi có, các service/interface trải ngang, entity và enum ở dưới theo cụm; đồng bộ [builder](diagrams/07-class/class_diagram_pages.py), [rule](diagrams/07-class/rule.md), [thuyết minh](diagrams/07-class/Class-Diagrams-design.md) và tám PNG. Chuyển Project–ProjectSettings thành composition dựa trên thiết kế cấu hình riêng project và code ProjectSetting; các cặp khác giữ nguyên do chưa đủ căn cứ lifecycle. Không đổi requirement, BRD/PRD hoặc Use Case Spec.
- Validation: so sánh tám tab giữ ID, text và source/target, chỉ thay loại quan hệ Project–ProjectSettings; builder tái tạo byte-identical, validator 0 errors/0 warnings, score 0; xuất và xem tám PNG, sửa đường xuyên hộp phát hiện khi xem; kiểm tra `git diff --check`. Chưa kiểm tra in/chèn Word hoặc runtime.




## 2026-10-30 — Rút gọn luồng chính Research Run

- Điều chỉnh [Research Run](diagrams/09-state-machine/04-Research-Run-Orchestration.png): đặt các transition sang Waiting trực tiếp trên trục dọc, giữ nhánh quay lại ở phải và transition chung từ composite. Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), [diagram editable](diagrams/09-state-machine/State-Machine-Diagrams.drawio) và [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md). Không đổi requirement; các guard/effect đầy đủ vẫn lưu trong metadata.
- Validation: validator strict 0 lỗi, 0 cảnh báo; đã xuất và xem PNG; kiểm tra tái tạo và `git diff --check`. Validator hình học không chứng nhận đầy đủ ngữ nghĩa UML.

## 2026-10-30 — Bố cục dọc Research Run

- Sắp [Research Run](diagrams/09-state-machine/04-Research-Run-Orchestration.png) theo trục dọc; các nhánh chờ và tiếp tục đi hai bên, các nhánh kết thúc có hành lang riêng. Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), [diagram editable](diagrams/09-state-machine/State-Machine-Diagrams.drawio) và [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md); không thay đổi requirement hoặc transition.
- Validation: validator strict 0 lỗi, 0 cảnh báo; xuất và xem PNG, kiểm tra tái tạo và `git diff --check`.

## 2026-10-30 — Gom transition chung của Research Run

- Theo đính chính của người dùng, thay khung ngoài ở [Research Run](diagrams/09-state-machine/04-Research-Run-Orchestration.png) bằng composite Active run chứa Running và Waiting. Ba transition cancel, technical failure và token exhaustion đi từ composite đến Ended; các nhánh theo từng state vẫn riêng. Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), [diagram editable](diagrams/09-state-machine/State-Machine-Diagrams.drawio), [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md) và [rule](diagrams/09-state-machine/rule.md). Không đổi requirement.
- Validation: validator strict 0 lỗi, 0 cảnh báo; xuất và xem PNG, kiểm tra tái tạo và `git diff --check`.

## 2026-10-30 — Rút ngắn đường gấp Class Diagram

- Chuyển sáu đường gấp thành đường chéo trong [Class Diagram editable](diagrams/07-class/Class-Diagram-Authentication-Account.drawio), gồm `checks platform rights`; cập nhật [builder](diagrams/07-class/class_diagram_pages.py), [thuyết minh](diagrams/07-class/Class-Diagrams-design.md) và PNG Authentication, Data, Administration. Điều chỉnh nhãn multiplicity của association chéo; ba tuyến gấp còn lại tránh class/đường trung gian. Đây là chỉnh trình bày, không đổi requirement hoặc BRD/PRD/Use Case Spec.
- Validation: so sánh nội dung và loại/chiều connector trước/sau, builder tái tạo ổn định, validator 0 errors/0 warnings, score 0; đã export và xem ba PNG, kiểm tra `git diff --check`. Chưa kiểm tra in hoặc chèn Word.


## 2026-10-30 — Sửa đường nối và thêm khung Research Run

- Đi lại các mũi tên vào choice trong [Research Engines](diagrams/09-state-machine/05-Research-Engines.png), thêm khung bao cho [Research Run](diagrams/09-state-machine/04-Research-Run-Orchestration.png); đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), [diagram editable](diagrams/09-state-machine/State-Machine-Diagrams.drawio), [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md) và [rule](diagrams/09-state-machine/rule.md). Khung là ranh giới trình bày, không thay đổi quan hệ state hay requirement.
- Validation: validator strict 0 lỗi, 0 cảnh báo; xuất và xem lại hai ảnh; kiểm tra tái tạo và `git diff --check`.

## 2026-10-30 — Đi dây Class Diagram tự nhiên hơn

- Đối chiếu trực tiếp bốn tab Class trong mẫu GreenLens và chỉnh 24 dependency thành các đường thẳng tỏa nhánh trên bảy tab của [diagram editable](diagrams/07-class/Class-Diagram-Authentication-Account.drawio); giữ tuyến gấp khúc nơi cần tránh hộp và giữ nguyên tab Research Engines. Đồng bộ [builder](diagrams/07-class/class_diagram_pages.py), [rule](diagrams/07-class/rule.md), [thuyết minh](diagrams/07-class/Class-Diagrams-design.md) và PNG bảy tab. Đây là thay đổi trình bày, không đổi requirement hay BRD/PRD/Use Case Spec.
- Validation: so sánh XML trước/sau giữ ID, nội dung, source/target, loại và chiều connector; builder tái tạo byte-identical; validator 0 errors/0 warnings, score 0; export và xem bảy PNG bị ảnh hưởng; `git diff --check` sạch. Chưa kiểm tra kích thước khi chèn Word.

## 2026-10-30 — Bổ sung contract connector cho Data Management

- Bổ sung `ConnectorFactory`, `Connector` và `GoogleSheetsConnector` vào [Class Diagram editable](diagrams/07-class/Class-Diagram-Authentication-Account.drawio), kèm dependency và realization; đồng bộ [builder](diagrams/07-class/class_diagram_pages.py), [PNG Data Management](diagrams/07-class/Class-Diagram-Data-Management.png) và [thuyết minh](diagrams/07-class/Class-Diagrams-design.md). Contract dựa trên code backend và flow import trong [Report IV](report/04-software-design-document.md); không bổ sung repository khi chưa có căn cứ. Đây là chi tiết thiết kế, không đổi requirement nên không sửa BRD/PRD/Use Case Spec.
- Validation: builder tái tạo ổn định, validator 0 errors/0 warnings, score 0; export và xem PNG tab Data Management; kiểm tra link nguồn và `git diff --check`. Các class hiện tại còn lại không bị thay nội dung. Chưa xác nhận runtime hoặc khả năng đọc khi chèn Word.

## 2026-10-30 — Rà soát quan hệ Class Diagram

- [Builder Class](diagrams/07-class/class_diagram_pages.py) và [builder Authentication](diagrams/07-class/build_authentication_account.py) khai báo loại connector tường minh, hỗ trợ các ký hiệu UML trong [rule](diagrams/07-class/rule.md); giữ dependency/association khi nguồn chưa chứng minh loại khác. Trong [editable tám tab](diagrams/07-class/Class-Diagram-Authentication-Account.drawio), sửa multiplicity đầu DecisionInboxItem thành `1` theo [Report IV §2.1.3](report/04-software-design-document.md), cập nhật [PNG AI PI](diagrams/07-class/Class-Diagram-AI-Principal-Investigator.png) và [thuyết minh](diagrams/07-class/Class-Diagrams-design.md). Không thay requirement hay BRD/PRD/Use Case Spec.
- Validation: builder tái tạo byte-identical; so sánh tám tab xác nhận giữ IDs, source/target và text ngoại trừ multiplicity nêu trên; validator 0 errors/0 warnings, score 0; xuất và xem PNG tab AI PI; kiểm tra `git diff --check`. Ký hiệu không đồng nghĩa xác nhận implementation/runtime.

## 2026-10-30 — Làm rõ cách chọn quan hệ Class Diagram

- Cập nhật [rule Class Diagram](diagrams/07-class/rule.md) để chọn loại quan hệ theo ngữ nghĩa và nguồn, quy định ký hiệu/chiều, và yêu cầu builder nhận loại tường minh thay vì suy từ multiplicity. Đối chiếu 33 tab Class trong file draw.io GreenLens do người dùng cung cấp và phần class specification trong report mẫu; phân biệt style trong mẫu với ngữ nghĩa cần xác minh. Đây là thay đổi quy tắc, không đổi requirement, BRD/PRD, nội dung diagram hoặc builder hiện tại.
- Kiểm kê 80 tab và thống kê style của 356 connector trong 33 tab Class từ XML; kiểm tra link nội bộ mới và `git diff --check`. Chưa render mẫu, chạy generator hay render diagram dự án vì không sửa diagram/builder.


## 2026-10-30 — Làm gọn State Machine Diagram

- Chỉnh ngăn tên composite Research Engines, rút gọn nhãn transition và bỏ tiêu đề/chú thích rời ngoài graph; giữ guard, effect, kết quả và phạm vi trong metadata và [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md). Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), [quy tắc](diagrams/09-state-machine/rule.md), [diagram chín tab](diagrams/09-state-machine/State-Machine-Diagrams.drawio), bản đăng nhập riêng và PNG. Đây là thay đổi trình bày, không đổi requirement.
- Kiểm tra: validator draw.io strict cho cả hai file đạt 0 lỗi, 0 cảnh báo; xuất và xem chín tab, kiểm tra tái tạo và `git diff --check`. Không xác nhận runtime hoặc khả năng đọc khi chèn Word.

## 2026-10-30 — Hợp nhất lịch sử tài liệu

- Giữ các mục changelog của hai nhánh và cập nhật hai liên kết diagram đã chuyển vị trí; ghi đường dẫn tài liệu Review 2 không còn trong repository dưới dạng văn bản. Merge không thay đổi requirement hoặc workflow, nên không sửa BRD/PRD/Use Case Spec.
- Validation: builder [Package Diagram](diagrams/05-package/build_package_diagram.py) tái tạo [editable](diagrams/05-package/Package-Diagram.drawio) byte-identical với `PYTHONUTF8=1`; validator strict có 0 errors và lần lượt 61, 104, 59 warnings cho Package, [System Architecture](diagrams/04-system-overview/System-Architecture-Diagram.drawio), [Deployment](diagrams/04-system-overview/Deployment-Diagram-Production.drawio). Đã xem ba PNG hiện có; chưa render lại. Kiểm tra liên kết changelog và `git diff --check`.

## 2026-10-30 — Research Engines dùng composite state

- Theo lựa chọn mới, [Research Engines](diagrams/09-state-machine/05-Research-Engines.png) gom bảy state chưa stale vào composite Current version (not stale), Stale ở ngoài. Một transition upstreamVersionChanged từ state cha áp dụng cho mọi state con khi pinned upstream có version mới, thay cho bảy nhánh lặp và chuỗi junction. Có initial ngoài vào composite và initial trong vào Draft; giữ nguyên state, nhánh checks/review, giới hạn revision và khoảng cách đều.
- Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), [editable](diagrams/09-state-machine/State-Machine-Diagrams.drawio), PNG tab 5, [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md), [rule](diagrams/09-state-machine/rule.md), [review](diagrams/09-state-machine/State-Machine-Diagrams-review.md), [inventory](diagrams/README.md). Đây là đổi cấu trúc biểu diễn, không đổi requirement/business rule nên không sửa BRD/PRD/Use Case Spec; không sửa XML các tab khác.
- Validation: builder tái tạo ổn định; kiểm tra hierarchy, đủ bảy state con, một transition invalidation kế thừa, không junction, đúng initial và giữ guard/effect; validator --strict --score đạt 0 errors/0 warnings, score 0. Export PNG tab 5 scale 2/border 20 và mở xem; link nội bộ mới và git diff --check đạt. Chưa kiểm tra runtime hoặc in/chèn Word; không commit/push.

## 2026-10-30 — Chia đều khoảng cách và dùng junction cho Research Engines

- Theo yêu cầu mới, [Research Engines](diagrams/09-state-machine/05-Research-Engines.png) có state/choice cao 80, bước hàng 200 và khoảng trống dọc 120 trước scale. Sáu nhánh invalidation từ trục chính nằm ngang dài bằng nhau; dùng chuỗi junction nối từng đoạn riêng về junction trung tâm trước Stale, không chồng dây và không đồng bộ. Checks failed vẫn có nhánh ngoài vào junction thấp nhất; giữ đủ bảy nguồn invalidation và guard/effect hiện có.
- Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), [editable](diagrams/09-state-machine/State-Machine-Diagrams.drawio), PNG tab 5, [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md), [rule](diagrams/09-state-machine/rule.md), [review](diagrams/09-state-machine/State-Machine-Diagrams-review.md). Đây là chỉnh bố cục/ký pháp, không đổi requirement nên không sửa BRD/PRD/Use Case Spec; các tab khác giữ nguyên XML.
- Validation: validator --strict --score đạt 0 errors/0 warnings, score 0; kiểm tra khoảng cách bằng geometry và đường đi của cả bảy nguồn qua junction tới Stale, không có trigger mới trên đoạn continuation; builder tái tạo ổn định, link mới và git diff --check đạt. Export tab 5 scale 2/border 20 và mở xem PNG. Chưa kiểm tra in/chèn Word; không commit/push.

## 2026-10-30 — Làm rõ bố cục Research Engines

- Theo phản hồi hình bị rối, sửa riêng [Research Engines PNG](diagrams/09-state-machine/05-Research-Engines.png): luồng chính một trục dọc, tách đường hồi tiếp checks/revision, bỏ hai junction và các thân chung; đủ bảy đường độc lập tới Stale. Nhãn vòng revision rút gọn bằng round, đặc tả đầy đủ vẫn giữ trong metadata/bảng truy vết.
- Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), [editable](diagrams/09-state-machine/State-Machine-Diagrams.drawio), [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md), [rule](diagrams/09-state-machine/rule.md), [review](diagrams/09-state-machine/State-Machine-Diagrams-review.md). Không đổi requirement/state/business rule nên không sửa BRD/PRD/Use Case Spec; giữ nguyên XML các tab khác, kể cả tab Dossier riêng hiện có.
- Validation: builder tái tạo ổn định; validator --strict --score đạt 0 errors/0 warnings, score 0; đối chiếu XML các tab khác không thay đổi, đủ bảy nhánh Stale và guard giới hạn revision. Export riêng tab 5 scale 2/border 20, mở xem PNG sau sửa; kiểm tra link nội bộ mới và git diff --check. Chưa kiểm tra in/chèn Word; không commit/push.

## 2026-10-30 — Một junction cho các nhánh Stale

- Dùng một junction gom các transition thay thế tới Stale trong [diagram](diagrams/09-state-machine/State-Machine-Diagrams.drawio); giữ các trạng thái checks theo Report IV, Checks failed nối trực tiếp. Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md) và [ảnh](diagrams/09-state-machine/05-Research-Engines.png). Thay đổi trình bày, không đổi BRD/PRD.
- Validator `--strict --score` 0 lỗi, 0 cảnh báo; ảnh đã xuất và xem.

## 2026-10-30 — Đi dây vuông góc các nhánh Stale

- Chuyển năm nhánh tới Stale sang đường vuông góc và các junction nối tiếp trong [diagram](diagrams/09-state-machine/State-Machine-Diagrams.drawio); giữ trigger từng nhánh, đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md), và [ảnh](diagrams/09-state-machine/05-Research-Engines.png). Bố cục không thay đổi BRD/PRD.
- Đã xuất và xem ảnh; validator `--strict --score`: 0 lỗi, 0 cảnh báo.

## 2026-10-30 — Junction cho các nhánh vào Stale

- Gom năm nhánh thay thế vào Stale bằng junction trong [State Diagram](diagrams/09-state-machine/State-Machine-Diagrams.drawio); giữ trigger và nguồn từng nhánh, Draft và Checks failed giữ đường ngoài. Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), [rule](diagrams/09-state-machine/rule.md), [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md) và [ảnh](diagrams/09-state-machine/05-Research-Engines.png). Chỉ đổi bố cục, không đổi BRD/PRD.
- Đã xem ảnh; validator `--strict --score` 0 lỗi, 0 cảnh báo.

## 2026-10-30 — Junction cho các nhánh revision

- Dùng junction gom hai nhánh revision về choice kiểm tra contract trong [State Diagram](diagrams/09-state-machine/State-Machine-Diagrams.drawio); giữ trigger, guard và effect riêng. Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), [rule](diagrams/09-state-machine/rule.md), [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md), [README](diagrams/README.md) và [ảnh](diagrams/09-state-machine/05-Research-Engines.png). Bố cục không thay đổi requirement, không cần sửa BRD/PRD.
- Validator `--strict --score`: 0 lỗi, 0 cảnh báo; đã xem ảnh xuất.

## 2026-10-30 — Chỉnh mũi tên tại choice của Research Engines

- Tách điểm nối hai transition trở về choice và dịch nhãn tránh chồng đường trong [diagram](diagrams/09-state-machine/State-Machine-Diagrams.drawio); đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py) và [ảnh](diagrams/09-state-machine/05-Research-Engines.png). Chỉ thay bố cục, không đổi BRD/PRD hoặc flow.
- Validator `--strict --score` 0 lỗi/0 cảnh báo; ảnh đã xuất để kiểm tra.

## 2026-10-30 — Chỉnh trình bày Research Engines State Diagram

- Bỏ khối mô tả khỏi hình, giãn điểm nối của các transition vào Stale trong [State Diagram](diagrams/09-state-machine/State-Machine-Diagrams.drawio); giữ nội dung nghiệp vụ và thuyết minh trong [inventory](diagrams/09-state-machine/State-Machine-Diagrams-design.md). Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py) và [ảnh Research Engines](diagrams/09-state-machine/05-Research-Engines.png). Không cần sửa BRD/PRD vì chỉ đổi bố cục.
- Đã xem ảnh xuất; validator `--strict --score` đạt 0 lỗi, 0 cảnh báo.

## 2026-10-30 — Chỉnh nhãn vòng lặp Project

- Đưa nhãn `project updated` xuống dưới cạnh vòng lặp hẹp trong [State Diagram](diagrams/09-state-machine/State-Machine-Diagrams.drawio), đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py) và [ảnh Project](diagrams/09-state-machine/02-Project-Workspace.png). Đây là thay đổi bố cục, không đổi requirement.
- Validator `--strict --score`: 0 lỗi, 0 cảnh báo; đã xem ảnh xuất.

## 2026-10-30 — Tách vòng đời Dossier trong State Diagram

- Tách Dossier Version khỏi Project Workspace thành tab thứ chín trong [State Machine Diagram](diagrams/09-state-machine/State-Machine-Diagrams.drawio), giữ tám tab nhóm hiện có và graph/guard gốc. [Builder](diagrams/09-state-machine/build_state_diagrams.py), [inventory](diagrams/09-state-machine/State-Machine-Diagrams-design.md), [rule](diagrams/09-state-machine/rule.md) và [diagrams README](diagrams/README.md) được đồng bộ. ResearchRun và Hand-off Object Version đã có sẵn ở tab tương ứng.
- Xuất và xem [Project](diagrams/09-state-machine/02-Project-Workspace.png) và Dossier Version (đã loại khỏi bộ hiện hành). Validator draw.io `--strict --score`: 0 errors, 0 warnings, score 0. Không đổi BRD, PRD hoặc report: thay đổi chỉ tách view diagram, không đổi requirement.


Định dạng theo [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/).
Mỗi phiên bản là một mốc tài liệu theo ngày. Đường dẫn là đường dẫn tương đối từ repository root.

## 2026-10-30 — Report 7 mục V: viết gọn theo mẫu SEP490

- Viết lại mục V của [Report 7 docx](deliverables/FA26SE115_Report7.docx) theo đúng khung của template `docs/example/2_SEP490/Report7_Final Project Report.docx` và bài mẫu GSU26SE41:
  - Mục 1–3 chỉ gồm bảng ngắn: Scope, Testing Types, Test Levels, Supporting Tools, Human Resources, Test Environment, Test Milestones.
  - Mục 4–5 gồm tên workbook Report 5 kèm ảnh chụp sheet và caption.
  - Mục V giảm từ khoảng 50 trang xuống 4 trang.
  - Bỏ 101 test case thiết kế "Not run", ma trận FR và catalogue benchmark.
- Nguồn nội dung là [S5 supplement](deliverables/supplements/S5-testing.md). Script [inject_report_v.py](deliverables/tests/inject_report_v.py) chèn nội dung vào docx và render ảnh từ workbook.
- Mục lục: đổi tên 4.1, 4.2, 5.1 và 5.2. Số trang cần update field trong Word.
- Không sửa [report/05-software-testing-documentation.md](report/05-software-testing-documentation.md) (leader). Mục V của docx giờ khác bản md này, cần báo leader.
- Unit Test workbook:
  - Sửa version Python từ 3.13 thành 3.12.
  - Dọn các hyperlink còn sót từ template ở sheet Functions và Statistics.
  - Thu hẹp cột N/A/B.
- Validation: render PDF bằng LibreOffice, xem lại các trang 175–179. Không còn hyperlink trỏ tới sheet không tồn tại.

## 2026-10-30 — Report 5: Unit Test và System Test Report

- Thêm [Unit Test workbook](<deliverables/FA26SE115_Report5_Unit Test.xlsx>) theo template SEP490: 40 function của management service, 330 UTCID (N 125 / A 113 / B 92). Spec nằm ở [unit_spec.py](deliverables/tests/unit_spec.py) và [unit_spec_more.py](deliverables/tests/unit_spec_more.py). Thêm nhóm 20 function thứ hai gồm Google sign-in, session, import dữ liệu, live view, integration, email/stream thông báo, settings và model admin, gate, send back, accept, replay, Local Node job và monitoring. Hai biểu đồ ở sheet Statistics được trỏ lại vào dòng Sub total và dời xuống dưới bảng. Kết quả P/F lấy từ JUnit của lần chạy pytest thật: `uv run --package management pytest -n 4 -m "not live and not bench"`, 1833 passed, 50 skipped, logos commit af201866. Tất cả 330 case đều Passed.
- Thêm [Test Report workbook](<deliverables/FA26SE115_Report5_Test Report.xlsx>): 8 feature, 58 system test case, chạy thật qua HTTP trên local docker stack 3 round (2026-10-30). Mỗi round đều ra 48 Passed, 1 Failed, 9 Pending. Hai lần chạy bị hỏng vì script không đăng nhập được (giới hạn số mã gửi cho mỗi email trong một giờ dẫn tới 401 dây chuyền). Đó là lỗi của script, không phải của app, nên không tính; kết quả được giữ ở `deliverables/tests/round*-aborted*.json`. Script đã được sửa để chờ mã mới tối đa 70 phút. Các case Pending là Research Run cần LLM provider (409 MODELS_NOT_CONFIGURED).
- Defect DEF-01 (ST-AD-03): Platform Admin không phải member vẫn đọc được dataset (HTTP 200), do `ProjectAccess.can_read_raw_data` trả True khi `is_admin`. Điều này mâu thuẫn với BR-06 / UC-02 trong [report/03](report/03-software-requirements-specification.md). Cần báo leader.
- Script sinh và dữ liệu ở [deliverables/tests/](deliverables/tests/). Không sửa BRD/PRD/Use Case Spec, vì đây là artifact kiểm thử.
- Validation: render cả hai workbook bằng LibreOffice, kiểm tra công thức thống kê ra 48/1/9/58 và 139 case.
## 2026-10-30 — Khôi phục State Diagram Data Management

- Theo yêu cầu mới, [tab Data Management](diagrams/09-state-machine/03-Data-Management.png) mô tả vòng đời một Local Node pairing với project: Unpaired, Paired online, Paired offline, Revoked. Nguồn UC-08/31 và FR-85/87/110/241/242; state là nhãn khái niệm, không khẳng định enum triển khai. Revocation từ online/offline chặn local jobs, nêu lý do và giữ published objects readable; final chỉ kết thúc pairing hiện tại, không tự thêm re-pairing.
- Khôi phục reason node_offline và hai transition local job blocked/Node reconnects trong [Run](diagrams/09-state-machine/04-Research-Run-Orchestration.png). Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), [editable](diagrams/09-state-machine/State-Machine-Diagrams.drawio), [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md), [rule](diagrams/09-state-machine/rule.md), [review](diagrams/09-state-machine/State-Machine-Diagrams-review.md), [inventory](diagrams/README.md), ghi chú [Report IV](report/04-software-design-document.md#312-local-node-fe-12) và [Class](diagrams/07-class/Class-Diagrams-design.md). Giữ nguyên thiết kế Class editable. Đây là khôi phục view thiết kế của requirement đã có; BRD/PRD/Use Case Spec không thay đổi, không xác nhận chức năng Local Node đã triển khai.
- Validation: builder và kiểm tra tái tạo, graph/state/transition; validator `--strict --score` đạt 0 errors/0 warnings, score 0. Export lại hai tab thay đổi scale 2/border 20, mở xem cả hai PNG. Kiểm tra link nội bộ mới và git diff --check; doclint tài liệu State đạt 0 errors/4 warnings đường dẫn trong văn bản. Chưa kiểm chứng backend, runtime hoặc in/chèn Word; không commit/push.

## 2026-10-30 — Hiệu chỉnh State Diagram sau review

- Sửa [builder](diagrams/09-state-machine/build_state_diagrams.py) để giữ transition-spec trước relabel/style; khôi phục guard và effect AI PI, metadata confirm/overturn; nhánh kết thúc Run hiển thị result, Dossier export có effect export/audit.
- Research Engines dùng event revision checks completed sau khi có kết quả, guard và bộ đếm tối đa hai vòng revision theo IV 3.11; ghi rõ Under review bao gồm revision work. Làm rõ phạm vi một version và Stale giữ lịch sử, không tự refresh; không thêm transition phục hồi chưa chốt. Retry email ghi proposed, không dùng integration_deliveries để khẳng định email retry. Monitoring bỏ choice chỉ đọc status, nối trực tiếp Active → Resolved bằng resolution reported.
- Đồng bộ [editable tám tab](diagrams/09-state-machine/State-Machine-Diagrams.drawio), tám PNG, [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md), [rule](diagrams/09-state-machine/rule.md), [trạng thái xử lý review](diagrams/09-state-machine/State-Machine-Diagrams-review.md#trạng-thái-sau-hiệu-chỉnh). Các thay đổi làm rõ thiết kế theo requirement hiện có, không đổi scope/actor/business rule nên không sửa BRD/PRD/Use Case Spec. Giữ các thay đổi Class/report/inventory có sẵn; Authentication không đổi model.
- Validation: builder chạy và tái tạo byte-identical; validator `--strict --score`: 0 errors/0 warnings, score 0. Kiểm tra graph/guard/effect, 8 tab/83 transition và final không outgoing. Export tám PNG scale 2/border 20 bằng draw.io CLI; mở xem sáu tab thay đổi. Doclint ba tài liệu: 0 errors/4 warnings đường dẫn trong văn bản; link nội bộ mới và `git diff --check` đạt. Quét toàn changelog phát hiện ba link cũ hỏng ngoài phạm vi: diagrams/11-optional/System-Context-Diagram.drawio, diagrams/11-optional/AI-Research-Experimentation-Platform-Use-Case.drawio và docs/example/SWP490_R2_Huong-dan-chuan-bi-Review-2_1.pdf; giữ nguyên và ghi nhận. Không kiểm chứng backend/runtime hoặc in A4/chèn Word; không commit/push.

## 2026-10-30 — Review học thuật bộ State Diagram

- Thêm [bản review State Diagram](diagrams/09-state-machine/State-Machine-Diagrams-review.md) theo góc nhìn giảng viên kỹ thuật phần mềm: ưu tiên lỗi mất guard/effect AI PI khi rút gọn nhãn, review loop chưa thể hiện giới hạn revision, identity/phục hồi sau Stale, cách trình bày reason/result Run và transition email retry còn là đề xuất.
- Chỉ bổ sung nhận xét và kế hoạch sửa; chưa thay đổi requirement, builder, editable hoặc PNG nên không sửa BRD/PRD/Use Case Spec và không chạy generator ghi đè artifact. Giữ nguyên thay đổi có sẵn.
- Validation: mở xem tám PNG hiện có; validator file chung `--strict --score` đạt 0 errors/0 warnings, score 0; kiểm tra trực tiếp XML 8 tab/85 transition và metadata AI PI. Kiểm tra link nội bộ mới và `git diff --check`; chưa kiểm chứng runtime, test case, đồng bộ pixel PNG/XML hoặc in/chèn Word. Nguồn ký pháp: [draw.io](https://www.drawio.com/docs/diagram-types/uml/state-diagrams/).

## 2026-10-30 — Sửa phạm vi Local Node, điểm kết thúc và nhánh Stale

- Theo xác nhận của người dùng, Local Node chưa triển khai: [bộ State Diagram](diagrams/09-state-machine/State-Machine-Diagrams.drawio) giữ tám tab nhóm nhưng Data Management chỉ có ghi chú phạm vi; bỏ lifecycle Local Node và hai transition node_offline của Run, giữ decision/budget_review. Không bịa lifecycle thay thế. [Report IV](report/04-software-design-document.md#312-local-node-fe-12) và [thuyết minh Class](diagrams/07-class/Class-Diagrams-design.md) ghi rõ Local Node là thiết kế dự kiến; không tái sinh editable Class hoặc ghi đè các sửa đổi Class đang có. Đây là thu hẹp view theo phạm vi triển khai được người dùng xác nhận, không xóa requirement dự kiến trong BRD/PRD/Use Case Spec.
- Thêm completion tới final cho Archived, Superseded, sáu kết quả Decision Item, Sent/Skipped và Resolved alert. Mỗi nhánh có final riêng để tránh đường gom dài; lịch sử vẫn lưu. Không gắn final cho Stale/Accepted/Locked hoặc Failed vì còn invalidation/rework/retry. Giữ hai final Auth/Run.
- Đối chiếu IV 3.4.3 xác nhận mọi state object có thể stale; giữ bảy mũi tên độc lập tới một Stale, đổi năm đường gấp thành fan thẳng có thứ tự, giữ hai hành lang ngoài. Không có thân chung/junction hoặc state trùng. Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), tám PNG, [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md), [rule](diagrams/09-state-machine/rule.md) và [inventory](diagrams/README.md#09-state-machine). Ký pháp đối chiếu [draw.io](https://www.drawio.com/docs/diagram-types/uml/state-diagrams/) và [Visual Paradigm](https://www.visual-paradigm.com/guide/uml-unified-modeling-language/about-state-diagrams/).
- Validation: tám tab, 85 transition, 13 final không outgoing; Data Management không có state/transition; Run chỉ hai waiting reason; Object giữ bảy nhánh vào Stale. Repeat-build byte-identical editable/thuyết minh. Validator strict/score: 0 errors, 0 warnings, score 0; export tám PNG và xem contact sheet, mở riêng Object. Doclint bốn file State/rule/inventory/Report IV: 0 errors, 2 warnings đường dẫn builder. Thuyết minh Class có 3 lỗi tên cũ và 3 warnings trong nội dung có sẵn ngoài đoạn ghi chú mới; không sửa phần đó. Link entry mới và git diff --check đạt. Chưa kiểm tra runtime, A4 hoặc Word; không stage/commit/push.

## 2026-10-30 — Sửa nhãn Final trong bảng thuyết minh State Diagram

- Khi giải thích luồng cho người dùng, phát hiện formatter ghi mọi node tròn không nhãn là Initial. Sửa [builder](diagrams/09-state-machine/build_state_diagrams.py) và regenerate [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md): Ended → Final, không phải quay về Initial. Không đổi graph, geometry hoặc nghiệp vụ nên không sửa BRD/PRD/Use Case Spec.
- Validation: editable byte-identical trước/sau; kiểm tra bảng có Ended → Final và không còn Ended → Initial. Doclint thuyết minh: 0 errors/2 warnings đường dẫn builder; link entry mới và git diff --check đạt. Không cần export lại ảnh vì graph không đổi; không stage/commit/push.

## 2026-10-30 — Tham khảo hình State Diagram của report FI2M

- Đọc file mẫu `C:/Users/ADMIN/Downloads/Copy of 9927_HCM_SU26SE109_GSU41_HCM_GSU26SE41_FI2M_Report7_Final_Project_Report.docx.md`, giải mã và mở nguyên bản 12 ảnh State Diagram nhúng base64. [Bảng tham khảo](diagrams/09-state-machine/State-Machine-Diagrams-design.md#report-mẫu-tham-khảo-hình) ghi image ID/caption, SHA-256 và phạm vi áp dụng. Mẫu có cả lifecycle entity (Account/Audit/Maintenance/Disposal) và flow chức năng (Venue/Booking); dùng ảnh để chọn cách trình bày, không nhập nghiệp vụ thiết bị/venue hoặc lỗi caption/ảnh cắt của mẫu.
- Áp dụng profile compact chung: state/spacing gọn hơn, Arial state 12/transition 11, nhãn bằng lời như User cancels/Node reconnects/All stages accepted; chuyển toàn bộ nhánh stale thành đường vuông góc có hành lang riêng. Run giữ ba state, ba reason/bốn result và chín nhánh kết thúc; bỏ ô context kỹ thuật khỏi ảnh nhưng giữ field và trigger/guard/effect đầy đủ trong transition-spec/bảng nguồn. Không giảm transition hoặc đổi source/target để làm hình gọn.
- Đồng bộ [builder chung](diagrams/09-state-machine/build_state_diagrams.py), [builder Auth](diagrams/09-state-machine/build_email_code_state.py), [file tám tab](diagrams/09-state-machine/State-Machine-Diagrams.drawio), standalone Auth, chín PNG, [rule](diagrams/09-state-machine/rule.md) và [ghi chú Auth](diagrams/09-state-machine/Sign-In-With-Email-Code-design.md). Hai builder dùng chung profile, áp dụng idempotent tránh scale hai lần. Không đổi requirement/actor/business flow nên không sửa BRD/PRD/Use Case Spec hoặc Word; giữ thay đổi Class của người dùng.
- Validation: tám tên/thứ tự tab khớp Class; 83 transition/9 initial/2 final/8 choice có predicate, không mất state/nhánh Run/Object, không frame/composite/junction hoặc state lặp; các nhãn rút gọn giữ transition-spec đầy đủ. Builder tái tạo byte-identical model/inventory, standalone Auth khớp tab đầu. Validator `--strict --score` file chung và standalone: 0 errors/0 warnings, score 0. Export chín PNG scale 2/border 20 nền trắng; mở riêng Project/Run/Object và xem contact sheet tám tab sau áp dụng profile, kiểm tra lại nhãn stale cuối. Doclint bốn file rule/inventory/thuyết minh: 0 errors/3 warnings đường dẫn builder; link entry mới và `git diff --check` đạt. Chưa kiểm tra in A4/chèn Word hoặc runtime; không stage/commit/push.

## 2026-10-30 — Rà ký pháp và guard theo hai hướng dẫn UML

- Đối chiếu [Visual Paradigm](https://www.visual-paradigm.com/guide/uml-unified-modeling-language/about-state-diagrams/) và [draw.io](https://www.drawio.com/docs/diagram-types/uml/state-diagrams/); bổ sung [bảng review và ánh xạ guard](diagrams/09-state-machine/State-Machine-Diagrams-design.md#review-uml-theo-hai-hướng-dẫn). Phân biệt yêu cầu UML với profile người dùng (tám tab, câu hỏi trong choice, trái/phải, không frame/composite/junction).
- Chuẩn hóa tám choice: nhãn [Yes]/[No] là tên ngắn của guard, có guard-expression boolean và bảng predicate, không phải trigger mới ở đường ra choice. Bổ sung guard Run trên ảnh; field reason/result chuyển sang UML comment với nét đứt không mũi tên, tên state thuần. AI PI dùng event userDecisionSubmitted trước choice confirm/overturn; email dùng dispatchRequested/deliveryResultReceived. Không để choice làm nơi chờ user/event.
- Đồng bộ [builder chung](diagrams/09-state-machine/build_state_diagrams.py), [builder Auth](diagrams/09-state-machine/build_email_code_state.py), [file tám tab](diagrams/09-state-machine/State-Machine-Diagrams.drawio), standalone Auth, chín PNG, [rule](diagrams/09-state-machine/rule.md), [ghi chú Auth](diagrams/09-state-machine/Sign-In-With-Email-Code-design.md) và [inventory](diagrams/README.md#09-state-machine). Auth giữ geometry/state/flow, chỉ chuẩn hóa guard. Không đổi requirement/actor/flow nghiệp vụ nên không sửa BRD/PRD/Use Case Spec hoặc Word; không chạm thay đổi Class của người dùng.
- Validation: audit tám tab/83 transition nét liền, chín initial đúng bậc vào/ra và không guard/trigger trên đường khởi tạo, hai final không outgoing, tám choice có predicate riêng; graph reachable và state không lặp. Hai comment link là nét đứt/không mũi tên và được loại khỏi transition audit. Builder tái tạo byte-identical editable/inventory; standalone và tab Auth khớp model. Validator `--strict --score` của file chung/standalone: 0 errors/0 warnings, score 0. Xuất chín PNG scale 2/border 20, xem ảnh Auth/Run/AI PI và contact sheet; tăng khoảng cách nhãn Run và xem lại sau sửa cuối. Doclint bốn file rule/inventory/thuyết minh: 0 errors/3 warnings đường dẫn builder; link entry mới và `git diff --check` đạt. Đây là review ký pháp/ngữ nghĩa thiết kế và kiểm tra cấu trúc/ảnh, không phải chứng nhận formal UML hoặc runtime test; các lifecycle đề xuất từ schema vẫn ghi rõ giới hạn nguồn. Không stage/commit/push.

## 2026-10-30 — Chuẩn hóa State Diagram thành vòng đời UML liền mạch

- Sửa [bộ tám tab](diagrams/09-state-machine/State-Machine-Diagrams.drawio) theo phản hồi người dùng: bỏ toàn bộ state bản sao và các cụm sự kiện rời; một state chỉ xuất hiện một lần trong cùng vòng đời, mọi state có đường tới từ initial. Giữ tám nhóm theo Class, không thêm frame ngoài/composite/junction.
- Research Run dùng ba state Running/Waiting/Ended theo FR-21 và RunState của Class; ba waiting reason và bốn ending result là field, không nhân thành state mới. Tách từng transition có trigger/guard/effect rõ và gán reason/result; Ended completion tới final, không hàm ý xóa record. Hand-off Object có một Stale duy nhất và đủ bảy transition trực tiếp từ các state áp dụng. Các đường chuyển trạng thái là nét liền, mũi tên mở; event/effect là nhãn thiết kế, không khẳng định tên API/event implementation.
- Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), tám PNG, [nguồn/transition mapping](diagrams/09-state-machine/State-Machine-Diagrams-design.md), [rule](diagrams/09-state-machine/rule.md) và [inventory](diagrams/README.md#09-state-machine). Đối chiếu [draw.io UML state machine](https://www.drawio.com/docs/diagram-types/uml/state-diagrams/). Không đổi requirement/actor/business flow nên không sửa BRD/PRD/Use Case Spec hoặc Word; giữ nguyên model Auth đã duyệt và các thay đổi Class của người dùng.
- Validation: audit tám tên/thứ tự tab khớp Class, 83 transition; state không lặp, reachability theo cell thật không cần coalesce alias; final không có outgoing, không dashed transition hoặc chấm gom nhỏ. Run có đúng ba state/ba reason/bốn result/chín transition riêng vào Ended; Object có một Stale/bảy source. Model Auth giữ nguyên; TC reference tồn tại trong Report7. Builder tái tạo byte-identical editable/inventory. Validator `--strict --score`: 0 errors/0 warnings, score 0; export đủ tám PNG scale 2/border 20, mở riêng Run/Object và xem contact sheet cuối. Doclint ba file rule/inventory/thuyết minh: 0 errors/2 warnings đường dẫn builder; link entry mới và `git diff --check` đạt. Đây là kiểm tra cấu trúc, truy vết và ảnh, không phải chứng nhận formal UML hoặc runtime test; chưa kiểm tra in A4/chèn Word, không stage/commit/push.

## 2026-10-30 — State Diagram nối trực tiếp, bỏ chấm gom nhỏ

- Theo phản hồi người dùng, sửa [bộ tám tab](diagrams/09-state-machine/State-Machine-Diagrams.drawio): không còn junction/chấm gom nhỏ, khối lồng hoặc nhãn end event. Local Node, Dossier và Decision Item nối thẳng từ trạng thái nguồn đến đích. Run bỏ chuỗi câu hỏi phân loại kết thúc; mỗi mũi tên ghi sự kiện cụ thể.
- Tách các nhánh dùng chung của Run và Hand-off Object thành cụm tình huống có tiêu đề trong cùng tab; lặp lại state nguồn để đọc đường đi trực tiếp, có model-state ánh xạ về cùng một trạng thái nghiệp vụ. Nhãn như Waiting for Local Node, Under review, Ready for acceptance thay các code khó đọc; code nguồn và điều kiện/effect giữ trong [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md).
- Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), năm PNG bị ảnh hưởng, [rule](diagrams/09-state-machine/rule.md) và [inventory](diagrams/README.md#09-state-machine). Không thay requirement/actor/business flow nên không sửa BRD/PRD/Use Case Spec hoặc Word; giữ nguyên bản Authentication đã duyệt và các thay đổi Class Diagram của người dùng.
- Validation: audit tám tên/thứ tự tab khớp Class, model Auth giữ nguyên, 86 transition/8 choice Yes-No; không có vertex chấm nhỏ, frame/composite hoặc nhãn end event. Kiểm tra reachability theo model-state, đủ tám state Run và 13 nhánh kết thúc trực tiếp, đủ bảy nhánh object → stale; TC reference tồn tại trong nguồn. Builder tái tạo byte-identical editable/inventory; validator `--strict --score`: 0 errors/0 warnings, score 0. Export lại năm PNG scale 2/border 20 và mở xem; nhãn Run được kiểm tra lại sau sửa cuối. Doclint rule/inventory/thuyết minh: 0 errors/2 warnings đường dẫn builder; link entry mới và `git diff --check` đạt. Chưa kiểm chứng runtime, in A4 hoặc chèn Word; không stage/commit/push.

## 2026-10-30 — State Diagram theo tám nhóm, bỏ khối lồng

- Theo phản hồi người dùng, sửa [file chung](diagrams/09-state-machine/State-Machine-Diagrams.drawio) từ bảy tab theo entity sang tám tab đúng tên/thứ tự nhóm Class Diagram. Người dùng chọn giữ đầy đủ trạng thái và nhánh, bỏ khối lồng và rút ngắn nhãn. Authentication giữ nguyên model đã duyệt; Project và Dossier là hai vòng đời độc lập trong tab Project Workspace, Hand-off Object nằm ở Research Engines; sáu placeholder entity vẫn đủ.
- Trải phẳng toàn bộ composite, dùng junction nhỏ gom các đường end/stale/revocation có cùng nghĩa; các điều kiện/effect dài giữ trong metadata và [thuyết minh](diagrams/09-state-machine/State-Machine-Diagrams-design.md). Bổ sung Notifications & Integrations và Administration & Monitoring từ status schema/hành vi Report7; các transition suy ra còn là đề xuất, không khẳng định enum đủ chứng minh transition triển khai.
- Đồng bộ [builder](diagrams/09-state-machine/build_state_diagrams.py), tám PNG nhóm, [rule](diagrams/09-state-machine/rule.md) và [inventory](diagrams/README.md#09-state-machine). Không đổi BRD/PRD/Use Case Spec hoặc placeholder Word; đây là thay cách chia view và trình bày, không chốt thêm nghiệp vụ triển khai. Giữ thay đổi Class Diagram đang có của người dùng.
- Validation: tên/thứ tự 8 tab khớp Class Diagram; model Authentication giữ nguyên; 97 transition/11 choice có câu hỏi và Yes-No; mọi state có đường tới, không còn frame/composite. Kiểm tra đủ tám leaf state của Run, tám state Object và bảy nhánh stale, revocation từ cả hai state Node. Metadata source/test đầy đủ, TC ID tồn tại trong Report7. Builder tái tạo byte-identical editable/inventory; validator `--strict --score`: 0 errors/0 warnings, score 0. Xuất và mở xem tám PNG scale 2/border 20 nền trắng; thay bảy PNG cũ theo entity bằng tám PNG nhóm, giữ standalone Authentication đã duyệt. Doclint rule/inventory/thuyết minh: 0 errors/2 warnings đường dẫn builder; link entry mới và `git diff --check` đạt. Không kiểm chứng runtime, in A4/chèn Word; không stage/commit/push.

## 2026-10-30 — Bộ State Diagram chung bảy tab theo Report7

- Tạo [file draw.io chung](diagrams/09-state-machine/State-Machine-Diagrams.drawio) có bảy tab: Sign In With Email Code đã duyệt, Project, Local Node, Research Run, Hand-off Object, Dossier, Decision Item. Phủ đủ sáu placeholder State Machine của `C:/Users/ADMIN/Downloads/xFA26SE115_Report7.md`; không tự thêm lifecycle cho các nhóm report ghi không có main entity. Bản Authentication standalone được giữ làm nguồn đã duyệt.
- Thêm [builder](diagrams/09-state-machine/build_state_diagrams.py), bảy PNG theo [inventory/nguồn/truy vết từng transition](diagrams/09-state-machine/State-Machine-Diagrams-design.md). Đồng bộ [rule](diagrams/09-state-machine/rule.md), [inventory chung](diagrams/README.md#09-state-machine) và [ghi chú bản thử](diagrams/09-state-machine/Sign-In-With-Email-Code-design.md). Mỗi diagram là một tab trong file chung; không có frame `stm`, choice có câu hỏi/Yes-No, nhãn trên đường nối nền trắng. Composite state gom transition nghiệp vụ áp dụng chung cho state con, không phải frame trang.
- Run có đủ ba waiting reason/bốn ended outcome; Hand-off Object có checks/review/acceptance/lock/stale; Dossier theo từng version, approvals không mang sang version mới; Decision Item phân biệt human answer, tentative confirm/overturn, pinned/spending timeout và đóng pending item khi cancel run. Các nhãn Project/Node/Decision Item suy ra từ mô tả hành vi được nêu rõ là thiết kế khái niệm, không khẳng định enum implementation.
- Không đổi requirement/actor/business rule hoặc flow sản phẩm nên không sửa BRD/PRD/Use Case Spec; chưa thay placeholder/chèn PNG vào Word. Không thêm reopen/restore/retry terminal state khi report chưa định nghĩa.
- Validation: builder tái tạo byte-identical cả editable/inventory; audit phủ 6/6 placeholder + Authentication, 7 tab/60 transition/5 choice có câu hỏi và Yes-No hai bên; model Authentication giữ nguyên bản đã duyệt, từng transition mới có source/test reference và các TC ID tồn tại trong nguồn. Validator `--strict --score`: 0 errors/0 warnings, score 0. Xuất đủ bảy PNG scale 2/border 20/nền trắng bằng draw.io CLI, mở từng diagram và xem contact sheet sau export cuối; sửa route/label ở Hand-off Object và Decision Item. Doclint bốn file rule/inventory/thuyết minh: 0 errors/3 warnings đường dẫn builder. Link trong entry mới và `git diff --check` đạt. Chưa kiểm tra runtime, in A4 hoặc chèn Word; test reference không phải kết quả thực thi. Không stage/commit/push.

## 2026-10-30 — Bỏ khung ngoài State Diagram

- Bỏ frame và tiêu đề `stm` ngoài cùng theo yêu cầu người dùng; giữ graph, nội dung và bố cục tương đối. Đồng bộ [builder](diagrams/09-state-machine/build_email_code_state.py), editable (đã loại khỏi bộ hiện hành), PNG (đã loại khỏi bộ hiện hành), [rule](diagrams/09-state-machine/rule.md) và [thuyết minh](diagrams/09-state-machine/Sign-In-With-Email-Code-design.md).
- Chỉ chỉnh trình bày, không đổi nghiệp vụ nên không sửa BRD/PRD/Use Case Spec. Validation: regenerate; validator `--strict --score`: 0 errors/0 warnings, score 0; export PNG scale 2/border 20 và đã xem trực quan. Doclint rule/thuyết minh: 0 errors, 1 warning đường dẫn builder; `git diff --check` sạch.

## 2026-10-30 — Đặt nhãn State Diagram trên đường mũi tên

- Theo yêu cầu người dùng, đặt text transition (gồm Yes/No) trực tiếp trên đường nối, dùng nền trắng phía sau chữ; giữ node và hướng nhánh. Đồng bộ [builder](diagrams/09-state-machine/build_email_code_state.py), editable (đã loại khỏi bộ hiện hành), PNG (đã loại khỏi bộ hiện hành), [rule](diagrams/09-state-machine/rule.md) và [thuyết minh](diagrams/09-state-machine/Sign-In-With-Email-Code-design.md).
- Chỉ chỉnh vị trí nhãn, không đổi nghiệp vụ nên không sửa BRD/PRD/Use Case Spec. Validation: regenerate; validator `--strict --score`: 0 errors/0 warnings, score 0; PNG scale 2/border 20 đã export và xem trực quan. Doclint rule/thuyết minh: 0 errors, 1 warning đường dẫn builder; `git diff --check` sạch.

## 2026-10-30 — Chốt hình thoi có câu hỏi và nhánh Yes/No

- Theo yêu cầu người dùng, sửa [rule State Diagram](diagrams/09-state-machine/rule.md): câu hỏi bắt buộc nằm trong hình thoi, hai nhánh `No`/`Yes` tách trái/phải; bỏ hướng dẫn cũ thay Yes/No bằng guard bên ngoài.
- Đồng bộ [builder bản thử](diagrams/09-state-machine/build_email_code_state.py), editable (đã loại khỏi bộ hiện hành), PNG (đã loại khỏi bộ hiện hành) và [thuyết minh](diagrams/09-state-machine/Sign-In-With-Email-Code-design.md). Câu hỏi là `Is code correct and unexpired?`; No quay lại chờ mã, Yes sang Signed in. Effect được giải thích trong thuyết minh để nhãn nhánh gọn như mẫu.
- Chỉ đổi quy ước trình bày, không đổi điều kiện hoặc nghiệp vụ nên không sửa BRD/PRD/Use Case Spec. Validation: regenerate; validator `--strict --score`: 0 errors/0 warnings, score 0; xuất PNG scale 2/border 20 và kiểm tra trực quan; doclint và `git diff --check` kiểm tra sau lần sửa cuối.

## 2026-10-30 — Vẽ thử State Diagram Sign In With Email Code

- Thêm editable (đã loại khỏi bộ hiện hành), PNG (đã loại khỏi bộ hiện hành), [builder](diagrams/09-state-machine/build_email_code_state.py) và [thuyết minh/truy vết](diagrams/09-state-machine/Sign-In-With-Email-Code-design.md), cập nhật [inventory](diagrams/README.md#09-state-machine). Nguồn là Report7 người dùng gửi, III §3.2.1 và IV §3.1/§2.2.4.
- Bản thử mô hình hóa một lần đăng nhập: Signed out → Awaiting email code → choice mã đúng/chưa hết hạn → Signed in → final. Mã sai/hết hạn quay lại chờ mã; account tạo lần đầu nằm trong effect resolve account. Final chỉ kết thúc lần đăng nhập, không đóng session. Nhãn state là thiết kế khái niệm từ mô tả report, không xác nhận enum triển khai.
- Không đổi requirement hoặc flow nghiệp vụ nên không sửa BRD/PRD/Use Case Spec; chưa thay placeholder/chèn ảnh vào report. Google, sign-out, session expiry và resend ngoài phạm vi bản thử.
- Validation: builder chạy; validator `--strict --score` đạt 0 errors/0 warnings, score 0; export PNG scale 2/border 20 nền trắng và xem trực quan. Builder tái tạo byte-identical; lint thuyết minh/inventory/rule: 0 errors, 1 warning do link builder là đường dẫn source. Link entry mới hợp lệ; `git diff --check` sạch. Không kiểm tra runtime hoặc in A4.

## 2026-10-30 — Dọn khối thừa trong IV 3.4 Research Run Orchestration

- Xoá trong [Report 7 docx](deliverables/FA26SE115_Report7.docx) khối nội dung cũ nằm giữa tiêu đề 3.4 và 3.4.1 Class Diagram: 3.4.1–3.4.3 viewpoint cũ, 3.13 Budget and Cost, 3.14 Dossier, 3.19 Cross-Cutting Behavior cùng Figure IV-5, IV-6, IV-7, IV-12, IV-13. Khối này trùng số với mục 3.4.1 của template SEP490. Bản prod đã được người dùng xoá tương ứng.
- Xoá 5 dòng hình tương ứng trong mục lục. Số trang trong mục lục cần refresh trong Word.
- Không sửa [report/04-software-design-document.md](report/04-software-design-document.md) (khung của leader) và không cần sửa BRD/PRD/Use Case Spec, vì đây là lỗi sắp xếp trong docx.
- Validation: render PDF bằng LibreOffice, kiểm tra 3.4 nối thẳng vào 3.4.1 Class Diagram và không còn caption IV-5/6/7/12/13.

## 2026-10-30 — Cập nhật rule State Machine Diagram

- Cập nhật [rule state machine](diagrams/09-state-machine/rule.md) theo [Visual Paradigm](https://www.visual-paradigm.com/guide/uml-unified-modeling-language/about-state-diagrams/), [draw.io](https://www.drawio.com/docs/diagram-types/uml/state-diagrams/) và ảnh mẫu người dùng: bố cục dọc đen trắng, nhánh hai bên, phân biệt state với action/flowchart, trigger/guard/effect và choice.
- Sửa các ràng buộc cũ quá cứng: không bắt buộc final cho mọi vòng đời, không cấm fork/join hợp lệ, cho phép completion transition thiếu trigger, không ép event thì quá khứ hoặc effect theo tên code. Làm rõ initial/final, composite, mapping FR/test và kiểm tra ngữ nghĩa cùng ảnh export.
- Chỉ thay hướng dẫn vẽ và changelog; không đổi requirement, actor, rule nghiệp vụ hoặc flow sản phẩm nên không cần sửa BRD/PRD/Use Case Spec. Folder state machine hiện chỉ có rule, chưa có builder/editable/PNG cần regenerate.
- Validation: đối chiếu hai nguồn và bảng state Research Run/Hand-off Object trong [Software Design Document](report/04-software-design-document.md#342-state-viewpoint-run-state-machine); `python -I tools/doclint.py diagrams/09-state-machine/rule.md`: 0 errors/0 warnings; `git diff --check` sạch. Lint toàn bộ changelog còn 37 lỗi lịch sử (tên đã bỏ/link cũ), đã đối chiếu HEAD: không thêm lỗi mới; link trong entry mới hợp lệ. Không có thay đổi diagram để chạy render/validator.

## 2026-10-30 — Bổ sung Repository trong toàn bộ Sequence Diagram

- Theo yêu cầu người dùng, thêm một Repository giữa Service và Database trong 64 tab của tám file chính và bản Email Code standalone. Mỗi request dữ liệu có call Service → Repository → Database và reply ngược lại; không còn Service gọi trực tiếp Database. Tên Repository theo trách nhiệm service của từng page.
- Đồng bộ [builder chung](diagrams/08-sequence/build_sequence_groups.py), [định nghĩa flow](diagrams/08-sequence/sequence_flows.py), [builder Email Code](diagrams/08-sequence/build_sign_in_with_email_code.py), editable và PNG theo [inventory](diagrams/08-sequence/Sequence-Groups-design.md). Email Code dùng chung renderer/flow với tab đầu Authentication để tránh hai bản lệch nhau; luồng gửi mã, xác minh, tạo account lần đầu và mở session được giữ.
- Cập nhật [rule](diagrams/08-sequence/rule.md), [thuyết minh Email Code](diagrams/08-sequence/Sign-In-With-Email-Code-design.md) và [inventory chung](diagrams/README.md#08-sequence). Đây là bổ sung tầng thiết kế sequence, không đổi nghiệp vụ nên không sửa BRD/PRD/Use Case Spec; không sửa BE hoặc Class Diagram.
- Validation: regenerate đủ tám file/64 tab và standalone; kiểm tra từng page có đúng một Repository, mọi Database call/reply đi qua Repository, model Email Code standalone khớp tab đầu. Validator `--strict --score` trên chín file: 0 errors, 0 warnings, score 0. Xuất lại 65 PNG, xem contact sheet toàn bộ tab và mở riêng trang phức tạp. Bốn PNG dài (Local Job, Hypothesis, Independent Review, Execution) bị native exporter cắt cuối ở scale 2, đã xuất scale 1 và kiểm tra có đủ message cuối; các PNG còn lại scale 2, cùng border 20/nền trắng. `python -I tools/doclint.py`, link local và `git diff --check` đạt; không stage/commit/push.

## 2026-10-30 — Bộ Sequence Diagram theo tám nhóm chức năng

- Tạo tám folder, mỗi folder một file draw.io chính, mỗi sequence là một tab: [Authentication & Account](diagrams/08-sequence/01-authentication-account/Sequence-Diagrams-Authentication-Account.drawio) (5), [Project Workspace](diagrams/08-sequence/02-project-workspace/Sequence-Diagrams-Project-Workspace.drawio) (12), [Data Management](diagrams/08-sequence/03-data-management/Sequence-Diagrams-Data-Management.drawio) (10), [Research Run Orchestration](diagrams/08-sequence/04-research-run-orchestration/Sequence-Diagrams-Research-Run-Orchestration.drawio) (13), [Research Engines](diagrams/08-sequence/05-research-engines/Sequence-Diagrams-Research-Engines.drawio) (6), [AI Principal Investigator](diagrams/08-sequence/06-ai-principal-investigator/Sequence-Diagrams-AI-Principal-Investigator.drawio) (5), [Notifications & Integrations](diagrams/08-sequence/07-notifications-integrations/Sequence-Diagrams-Notifications-Integrations.drawio) (4), [Administration & Monitoring](diagrams/08-sequence/08-administration-monitoring/Sequence-Diagrams-Administration-Monitoring.drawio) (9).
- Nguồn là `C:/Users/ADMIN/Downloads/xFA26SE115_Report7.md`, đối chiếu [thiết kế class](diagrams/07-class/Class-Diagrams-design.md). Bộ 64 tab ánh xạ đủ 61 heading sequence ở IV 3.1–3.8, thêm Execution, Paper theo IV 3.5 và Local Job theo IV-12; Lock/Unseal của IV-10 nằm trong hai tab Experiment Design và Execution. [Inventory](diagrams/08-sequence/Sequence-Groups-design.md) có link từng PNG, vị trí nguồn, hash snapshot và ánh xạ caption cũ sang nghiệp vụ hiện hành; không khôi phục v3 flow đã bỏ.
- Thêm [builder](diagrams/08-sequence/build_sequence_groups.py) và [định nghĩa flow](diagrams/08-sequence/sequence_flows.py); cập nhật [rule sequence](diagrams/08-sequence/rule.md), [inventory chung](diagrams/README.md#08-sequence). Authentication đủ năm sequence; tab Email Code giữ nguyên model XML đã duyệt, bản standalone và builder cũ vẫn được giữ.
- Giữ phong cách người dùng chốt: không frame ngoài, nền trắng, tên actor tách chân, call/reply phân biệt, guard có hàng riêng, không activation lồng dài qua opt. Activation phủ đủ các reply thay thế theo cặp caller–callee. Các operation/persistence chưa chốt là đề xuất thiết kế; không tự định nghĩa endpoint hoặc xác nhận runtime. Không đổi requirement BRD/PRD/Use Case Spec hoặc placeholder Report7, nên không cần sửa các tài liệu nghiệp vụ đó.
- Luồng Google gồm mở consent, từ chối hoặc callback, xác minh identity và ánh xạ cùng verified email. Handle Must-Ask và Receive Notifications khởi tạo bởi event hệ thống trong context đã xác thực; user không cần mở UI để backend xử lý, chỉ nhận update khi connected và authorized.
- Validation: tái tạo ổn định tám file và inventory; ánh xạ đủ 61 heading sequence, 64 tab/64 PNG, mỗi folder đúng một draw.io chính; model XML Email Code khớp bản đã duyệt. Validator `--strict --score` trên tám file: 0 errors, 0 warnings, score 0. Xuất PNG từng tab bằng draw.io CLI scale 2/border 20 nền trắng; xem contact sheet của toàn bộ tab và mở riêng các trang có fragment phức tạp, kiểm tra lại hai trang event sau sửa cuối. `python -I tools/doclint.py`: 13 file, 0 errors/0 warnings; link local, whitespace file mới và `git diff --check` đạt. Chưa kiểm tra in A4/chèn Word hoặc runtime; giữ nguyên staged changes đã có, không stage/commit/push.

## 2026-10-29 — Kiến trúc hệ thống và deployment (IV 1.1)

- Vẽ lại [System Architecture Diagram](diagrams/04-system-overview/System-Architecture-Diagram.drawio) theo mẫu layered architecture: các tầng Users, Edge, Production VPS (gồm Application, Data, AI research) và External services, dải CI/CD bên dưới; dùng logo chính thức (Simple Icons), có tiêu đề, phiên bản, legend và line jump. Thay hình IV-1 cùng đoạn mô tả trong S4 và docx.
- Thêm [System Architecture Diagram](diagrams/04-system-overview/System-Architecture-Diagram.drawio) và [Deployment Diagram](diagrams/04-system-overview/Deployment-Diagram-Production.drawio) (UML 2.5: container Docker là node `«executionEnvironment»`, image là `«artifact»`). Nguồn: compose, workflow CI/CD của hai repo sản phẩm và thông tin hạ tầng do team cung cấp (1 Linux VPS + Dokploy, Cloudflare, LLM OpenAI/Gemini/OpenRouter). Theo yêu cầu dọn folder, chỉ giữ hai file `.drawio`; bỏ builder, PNG và các bản nháp Container/Component/CI-CD.
- Viết lại IV 1.1 trong [S4 supplement](deliverables/supplements/S4-design.md) và [Report 7 docx](deliverables/FA26SE115_Report7.docx):
  - Thu gọn từ 3 hình còn 2 hình: IV-1 System Architecture, IV-2 Deployment.
  - Đổi 1.1.4 thành 1.1.3.
  - Lùi số các hình IV phía sau xuống 1, tạo lại mục lục và sửa bảng viewpoint.
  - Không sửa `report/` (leader).
- Ghi nhận các giới hạn hiện tại: một VPS duy nhất, chưa có staging, chưa backup DB, chưa có giám sát bên ngoài.
- Nội dung khác với `report/` 1.1 cần báo leader:
  - Mục 1.1 mới mô tả hệ thống như đang chạy thật.
  - Engine `execution` và `paper` cùng Local Node chỉ được ghi là có trong thiết kế, chưa có trong bản phát hành hiện tại.
- Validation:
  - Builder chạy thành công.
  - Xuất PNG 200%, viền 20 px, kiểm tra bằng mắt không còn đường cắt hộp hay nhãn chồng.
  - Docx render qua LibreOffice; kiểm tra mục lục và các trang 115–119.

## 2026-10-29 — Vẽ thử Sequence Sign In With Email Code

- Chỉnh vùng bước 20–26 bị rối: bỏ activation lồng dài của `resolveUser`, mở rộng khung `opt`, rút gọn guard thành `[account not found]` và tăng khoảng cách trước message tạo tài khoản. Đồng bộ builder/editable/PNG và thuyết minh; regenerate, validator 0 errors/0 warnings, xem lại PNG và `git diff --check` đạt. Không đổi nghiệp vụ.

- Hạ nhãn actor `User` thêm 10 px theo phản hồi; đồng bộ builder/editable/PNG và thuyết minh. Regenerate, validator 0 errors/0 warnings, xuất PNG và kiểm tra trực quan; `git diff --check` đạt. Chỉ chỉnh trình bày, không đổi nghiệp vụ.

- Thêm [sequence editable](diagrams/08-sequence/Sequence-Diagram-Sign-In-With-Email-Code.drawio), [PNG](diagrams/08-sequence/Sequence-Diagram-Sign-In-With-Email-Code.png), [builder](diagrams/08-sequence/build_sign_in_with_email_code.py) và [thuyết minh/nguồn](diagrams/08-sequence/Sign-In-With-Email-Code-design.md) cho ô IV 3.1.2, dựa trên `C:/Users/ADMIN/Downloads/xFA26SE115_Report7.md` III 3.2.1 và IV 3.1; đối chiếu [thiết kế Authentication](diagrams/07-class/Authentication-Account-design.md).
- Bao phủ yêu cầu mã email, xác minh mã, `alt` mã sai/hết hạn và thành công, `opt` tạo tài khoản lần đầu, tiêu thụ mã và mở session. Tên operation theo Class Diagram đề xuất; chi tiết persistence là thiết kế khái niệm, không chốt endpoint hoặc cách truyền session. Không thay nghiệp vụ/BRD/PRD/Use Case Spec hoặc placeholder report; không đổi diagram khác.
- Validation: builder chạy thành công; validator cấu trúc 0 errors, 0 warnings, score 0; draw.io CLI xuất PNG zoom 200%, border 20 nền trắng, đã xem trực quan sau lần sửa cuối. `python -I tools/doclint.py` đạt; link local trong thuyết minh và entry này tồn tại; `git diff --check` sạch. Chưa kiểm tra in A4/chèn Word hoặc runtime backend.
- Theo phản hồi tiếp theo: bỏ khung `sd` ngoài cùng và tiêu đề của khung, giữ nguyên `alt`/`opt` và tương tác. Đồng bộ builder, editable, PNG và thuyết minh; regenerate, validator 0 errors/0 warnings, xuất lại PNG và xem trực quan; `git diff --check` đạt. Không đổi nghiệp vụ nên không cần sửa BRD/PRD/Use Case Spec.

## 2026-10-29 — Điều chỉnh rule Sequence Diagram theo hướng dẫn và ảnh mẫu

- Cập nhật [rule Sequence Diagram](diagrams/08-sequence/rule.md) theo [Visual Paradigm](https://www.visual-paradigm.com/guide/uml-unified-modeling-language/what-is-sequence-diagram/), [draw.io](https://www.drawio.com/docs/diagram-types/uml/sequence-diagrams/) và ảnh Admin/Audit Session người dùng gửi: bố cục actor–UI–controller–service–repository–database, call/reply, activation theo lần xử lý, đánh số message, fragment và checklist.
- Làm rõ khung `alt` phải bao cả nhánh lỗi và thành công, reply về caller trực tiếp, tên participant/API phải có nguồn; ảnh chỉ hướng dẫn phong cách. Giữ một file/một sequence và nguyên tắc gộp theo cấu trúc tương đương trong [inventory](diagrams/README.md#08-sequence).
- Phạm vi chỉ là quy tắc mô hình hóa, không đổi nghiệp vụ nên không cần sửa BRD/PRD/Use Case Spec. Folder `08-sequence` hiện chỉ có rule; không sửa hoặc regenerate diagram/builder, không có render check trong đợt này.
- Validation: đối chiếu hai hướng dẫn và quy tắc chung; `python -I tools/doclint.py` đạt (13 file, 0 errors, 0 warnings); kiểm tra link local trong rule và entry này, `git diff --check` đạt.

## 2026-10-29 — Co kích thước class theo nội dung

- Áp dụng chiều rộng theo tên lớp và thành viên cho cả tám tab trong [file draw.io chung](diagrams/07-class/Class-Diagram-Authentication-Account.drawio), thay hộp rộng đồng loạt bằng entity/enum gọn và service/controller rộng theo nhu cầu. Đồng bộ [builder chính](diagrams/07-class/build_authentication_account.py), [helper đo Arial/Pillow](diagrams/07-class/class_diagram_pages.py), tám PNG trong [inventory](diagrams/07-class/Class-Diagrams-design.md), [thuyết minh Authentication](diagrams/07-class/Authentication-Account-design.md) và [rule](diagrams/07-class/rule.md). Giữ cỡ chữ, nội dung, tâm cụm và chiều cao theo dòng; cập nhật port/waypoint/nhãn sau đổi chiều rộng.
- Chỉ sửa trình bày nên không cần sửa BRD/PRD/Use Case Spec. Validation: graph 8 tab/98 classifier không đổi nội dung, builder tái tạo ổn định, validator 0 errors/0 warnings (score 0), kiểm tra tuyến/khung ngăn và xuất/xem tám PNG; kiểm tra link mới và `git diff --check`.

## 2026-10-29 — Điều chỉnh sáu Class Diagram còn lại theo cụm

- Thay lưới đều trên sáu tab Project Workspace, Data Management, Research Run Orchestration, AI Principal Investigator, Notifications & Integrations và Administration & Monitoring bằng bố cục riêng theo quan hệ; giữ hướng trái → phải, thu khoảng cách dọc và đặt nhánh hỗ trợ gần lớp sử dụng. Đồng bộ [file editable tám tab](diagrams/07-class/Class-Diagram-Authentication-Account.drawio), [builder](diagrams/07-class/class_diagram_pages.py), sáu PNG và [thuyết minh/inventory](diagrams/07-class/Class-Diagrams-design.md), [rule](diagrams/07-class/rule.md).
- Chỉ đổi trình bày, không đổi nghiệp vụ nên không cần sửa BRD/PRD/Use Case Spec. Bảo toàn class/thành viên/nhãn/quan hệ của tám tab, giữ nguyên Authentication và Research Engines. Validation: builder tái tạo ổn định, validator 0 errors/0 warnings (score 0), kiểm tra tuyến không xuyên hộp khác, xuất và xem đủ sáu PNG, kiểm tra liên kết và `git diff --check`.

## 2026-10-29 — Bố trí Research Engines theo cụm quan hệ

- Chỉnh riêng tab Research Engines trong [file chung](diagrams/07-class/Class-Diagram-Authentication-Account.drawio): thay lưới lặp bằng cụm dữ liệu/giả thuyết, thực thi/review và nhánh Harness–Lock–Envelope; phối hợp quan hệ ngang/dọc với cao độ khác nhau. Nhãn dài xuống dòng trong hành lang. Đồng bộ [builder](diagrams/07-class/class_diagram_pages.py), [PNG](diagrams/07-class/Class-Diagram-Research-Engines.png), [rule](diagrams/07-class/rule.md) và [thuyết minh](diagrams/07-class/Class-Diagrams-design.md).
- Chỉ đổi trình bày, không đổi class/thành viên/quan hệ/nghiệp vụ; không cần sửa BRD/PRD/Use Case Spec. Validation: validator 0 errors/0 warnings, score 0; xuất và xem PNG, kiểm tra graph và bảy tab khác không đổi, builder tái tạo ổn định và `git diff --check`.

## 2026-10-29 — Kéo số sát đường association ngang

- Theo phản hồi, giảm offset dọc của multiplicity ngang từ 22 xuống 10 px trong [file chung](diagrams/07-class/Class-Diagram-Authentication-Account.drawio), giữ vị trí gần hai endpoint. Đồng bộ [helper](diagrams/07-class/class_diagram_pages.py), bảy PNG, [rule](diagrams/07-class/rule.md) và [thuyết minh](diagrams/07-class/Class-Diagrams-design.md). Chỉ đổi vị trí chữ, không đổi nghiệp vụ nên không cần sửa BRD/PRD/Use Case Spec.
- Validation: builder, validator 0 errors/0 warnings (score 0), export và xem PNG; bảo toàn nội dung graph, kiểm tra `git diff --check`.

## 2026-10-29 — Đặt multiplicity sát hai đầu association

- Theo phản hồi, đưa số về gần hai đầu nối trong [file chung](diagrams/07-class/Class-Diagram-Authentication-Account.drawio): tâm số cách endpoint 20 px thay vì 38 px, vẫn nằm ngoài hộp. Giữ số dọc sát trái đường và tên quan hệ bên phải; không đổi nội dung hoặc quan hệ. Đồng bộ [helper](diagrams/07-class/class_diagram_pages.py), bảy PNG, [rule](diagrams/07-class/rule.md) và [thuyết minh](diagrams/07-class/Class-Diagrams-design.md). Không đổi nghiệp vụ nên không sửa BRD/PRD/Use Case Spec.
- Validation: builder, validator 0 errors/0 warnings (score 0), export/xem các PNG bị ảnh hưởng và kiểm tra `git diff --check`.

## 2026-10-29 — Đưa multiplicity sát cạnh đường nối

- Điều chỉnh [Class Diagram chung](diagrams/07-class/Class-Diagram-Authentication-Account.drawio): multiplicity dọc lệch trái 20 px thay vì 76 px, giữ cách endpoint 38 px; tên association chuyển sang bên phải đường để không chạm số. Đồng bộ [helper](diagrams/07-class/class_diagram_pages.py), bốn PNG bị ảnh hưởng, [rule](diagrams/07-class/rule.md) và [thuyết minh](diagrams/07-class/Class-Diagrams-design.md). Không đổi class/quan hệ/nghiệp vụ nên không sửa BRD/PRD/Use Case Spec.
- Validation: builder, validator 0 errors/0 warnings (score 0), export và xem PNG; bảo toàn nội dung tám tab và `git diff --check`.

## 2026-10-29 — Tách chữ khỏi viền entity và class trung gian

- Sửa vị trí multiplicity trên toàn bộ association trong [file Class Diagram chung](diagrams/07-class/Class-Diagram-Authentication-Account.drawio): cách endpoint 38 px, lệch khỏi đường để không đè viền/stereotype hoặc nhãn giữa đường. Dịch `checks access` sang ngoài tuyến vòng bên trái, tránh AccountService. Giữ nguyên nội dung, class và tuyến đường; đồng bộ [builder Authentication](diagrams/07-class/build_authentication_account.py), [helper nhãn](diagrams/07-class/class_diagram_pages.py), bảy PNG, [rule](diagrams/07-class/rule.md) và [thuyết minh](diagrams/07-class/Class-Diagrams-design.md).
- Chỉ sửa trình bày nên không cần cập nhật BRD/PRD/Use Case Spec. Validation: builder tái tạo, bảo toàn graph tám tab/98 classifier, validator 0 errors/0 warnings (score 0), export/xem các PNG bị ảnh hưởng và `git diff --check`.

## 2026-10-29 — Tách nhãn quan hệ khỏi các đường song song

- Sửa nhãn controller trên sáu tab trong [file chung](diagrams/07-class/Class-Diagram-Authentication-Account.drawio): đặt phía trên đoạn ngang cuối trước class đích, giới hạn 130 px và xuống dòng; không đặt chữ giữa hai đường dọc gần nhau. Giữ nguyên nội dung nhãn, class và quan hệ. Đồng bộ [builder/layout](diagrams/07-class/class_diagram_pages.py), sáu PNG, [rule](diagrams/07-class/rule.md) và [thuyết minh](diagrams/07-class/Class-Diagrams-design.md); không đổi nghiệp vụ nên không sửa BRD/PRD/Use Case Spec.
- Validation: builder tái tạo, validator 0 errors/0 warnings (score 0); xuất lại và xem PNG, kiểm tra bảo toàn graph tám tab và `git diff --check`.

## 2026-10-29 — Gom gọn Class Diagram theo chiều trái → phải

- Theo phản hồi mới nhất, bỏ bố cục tỏa bốn phía trên sáu tab; trở về thứ tự controller → service → entity/enum. Controller ở cột trái, căn giữa nhóm service theo chiều dọc; hàng/cột gần nhau hơn, đường chia nhánh ngắn lên/xuống để hạn chế song song dài và khoảng rỗng. Đồng bộ [file chung](diagrams/07-class/Class-Diagram-Authentication-Account.drawio), [builder/layout](diagrams/07-class/class_diagram_pages.py), sáu PNG, [rule](diagrams/07-class/rule.md) và [thuyết minh](diagrams/07-class/Class-Diagrams-design.md).
- Chỉ đổi bố cục, giữ toàn bộ class/thành viên/nhãn/quan hệ; không đổi requirement nên không cần sửa BRD/PRD/Use Case Spec. Validation: builder tái tạo, so sánh graph tám tab, validator 0 errors/0 warnings (score 0), export và xem sáu PNG; kiểm tra link và `git diff --check`.

## 2026-10-29 — Đặt class nhiều kết nối vào giữa cụm

- Theo phản hồi người dùng, bố trí lại sáu tab trong [file Class Diagram chung](diagrams/07-class/Class-Diagram-Authentication-Account.drawio): controller ở giữa, chia nhánh lên/xuống và trái/phải, service/entity gần nhau; tách port để tránh dải đường song song hoặc đi chung đoạn. Authentication và Research Engines giữ nguyên bố cục. Đồng bộ [source layout](diagrams/07-class/class_diagram_pages.py), sáu PNG, [rule](diagrams/07-class/rule.md) và [thuyết minh](diagrams/07-class/Class-Diagrams-design.md).
- Không đổi class, thành viên, loại/chiều quan hệ hoặc nghiệp vụ nên không cần sửa BRD/PRD/Use Case Spec. Validation: so sánh ID/value/source/target trước–sau cho cả tám tab; builder tái tạo; validator 0 errors/0 warnings, score 0; PNG đã export và xem trực quan; `git diff --check` sạch. Không thay placeholder report hoặc các thay đổi Use Case không liên quan.

## 2026-10-29 — Hoàn thiện bộ Class Diagram chung 8 tab

- Mở rộng [file draw.io đang dùng](diagrams/07-class/Class-Diagram-Authentication-Account.drawio) thành tám tab: Authentication & Account, Project Workspace, Data Management, Research Run Orchestration, Research Engines, AI Principal Investigator, Notifications & Integrations, Administration & Monitoring. Giữ nguyên graph Authentication đã duyệt, thêm bảy PNG riêng theo phong cách không frame, trải ngang, mũi tên lớn có nhãn và ít góc gấp.
- Đồng bộ [builder](diagrams/07-class/build_authentication_account.py), [source bảy tab mới](diagrams/07-class/class_diagram_pages.py), [thuyết minh/ánh xạ nguồn và validation](diagrams/07-class/Class-Diagrams-design.md), [rule](diagrams/07-class/rule.md), [inventory](diagrams/README.md) và ghi chú Authentication. Các lớp/signature vẫn là thiết kế đề xuất dựa trên Report7 người dùng gửi và Report III/IV, không phải reverse-engineering implementation; không đổi requirement nên BRD/PRD/Use Case Spec và placeholder report giữ nguyên.
- Validation: builder tái tạo; inventory tám tab/98 classifier, kiểm tra bảo toàn graph Authentication, ID/edge target/link và tính lặp lại; validator chung 0 errors/0 warnings, score 0. draw.io CLI xuất PNG từng tab mới, đã xem trực quan; `git diff --check` sạch. GreenLens full-package gate không phù hợp với bộ chỉ có Class, đã ghi rõ missing-family/unknown-page trong thuyết minh; không báo pass profile đó. Chưa kiểm tra in A4/chèn Word/runtime.

## 2026-10-29 — Vẽ thử Class Diagram Authentication & Account

- Làm gọn đường nối theo phản hồi: căn port cùng tọa độ cho đường thẳng ngang/dọc, bỏ các đoạn gấp nhỏ, đặt waypoint theo hành lang với tối thiểu góc gấp cần thiết. Giữ nhãn, đầu mũi tên lớn và nội dung class. Đồng bộ builder/editable/PNG/thuyết minh; validator 0 errors/0 warnings, score 0; đã xuất lại PNG bằng draw.io CLI, xem trực quan và kiểm tra `git diff --check`.
- Sửa đầu mũi tên vào class: pin trên cạnh, thêm đoạn tiếp cận vuông góc, tăng đầu mở lên size 16/nét 1.5; khôi phục nhãn quan hệ theo ảnh mẫu. Đồng bộ builder/editable/PNG/thuyết minh, giữ nguyên nội dung lớp. Builder và validator đạt 0 errors/0 warnings (score 0); đã xuất/xem PNG và chạy `git diff --check`.
- Bỏ khung ngoài và tiêu đề frame theo yêu cầu; giữ tọa độ class và đường nối. Đồng bộ builder/editable/PNG và thuyết minh; validator 0 errors/0 warnings, đã xem PNG và kiểm tra `git diff --check`. Không đổi nghiệp vụ.
- Điều chỉnh bản xem thử theo phản hồi: trải ngang canvas 2320 × 1300, tăng khoảng cách các cụm, bỏ ghi chú/legend/trạng thái và nhãn diễn giải ngoài class, giữ multiplicity và tiêu đề. Đồng bộ builder, editable, PNG và thuyết minh; nghiệp vụ và thành viên class không đổi. Regenerate và xuất lại PNG; validator 0 errors/0 warnings, score 0; đã xem trực quan và chạy `git diff --check`.
- Thêm [Class Diagram editable](diagrams/07-class/Class-Diagram-Authentication-Account.drawio), [PNG preview](diagrams/07-class/Class-Diagram-Authentication-Account.png), [builder](diagrams/07-class/build_authentication_account.py) và [thuyết minh/ánh xạ nguồn](diagrams/07-class/Authentication-Account-design.md), dựa trên `xFA26SE115_Report7.md` người dùng gửi (III 3.2, IV 3.1) và đối chiếu [Report IV](report/04-software-design-document.md). Bao phủ passwordless email, Google sign-in, profile/onboarding, session/sign-out và quyền project/Platform Admin.
- Các lớp và signature là thiết kế đề xuất để duyệt vì slot IV 3.1.1 đang trống. Không thay placeholder/report hoặc BRD/PRD/Use Case Spec: không có thay đổi yêu cầu nghiệp vụ. Không sửa diagram khác hoặc các thay đổi Use Case đang có.
- Validation: chạy builder; validator báo 0 errors, 0 warnings, score 0; XML một page, 11 classifier; draw.io CLI xuất PNG scale 2/border 20 nền trắng và đã xem trực quan. Kiểm tra link local và `git diff --check`; chưa kiểm tra in A4/chèn Word hoặc runtime.

## 2026-10-29 — Điều chỉnh rule Class Diagram theo hướng dẫn và ảnh mẫu

- Cập nhật [rule Class Diagram](diagrams/07-class/rule.md) theo [Visual Paradigm](https://www.visual-paradigm.com/guide/uml-unified-modeling-language/what-is-class-diagram/), [draw.io](https://www.drawio.com/docs/diagram-types/uml/class-diagrams/) và hai ảnh tham chiếu: bố cục trái → phải, hộp UML trắng đen, signature, interface/abstract/enum, chiều quan hệ, role và multiplicity. Giữ 8 diagram theo nhóm feature; làm rõ ảnh không phải nguồn để thêm lớp hoặc công nghệ.
- Phạm vi chỉ là hướng dẫn mô hình hóa; không đổi nghiệp vụ nên không cần sửa BRD/PRD/Use Case Spec. Folder `07-class` hiện chỉ có rule, chưa có builder/diagram để regenerate hoặc render.
- Validation: đối chiếu rule với nguồn và quy tắc chung; kiểm tra link local và `git diff --check`. Chưa có validation/render của diagram.

## 2026-10-29 — Hoàn tác sửa diagram, bàn giao checklist tự vẽ

- Khôi phục [Use Case editable](diagrams/01-use-case/AI-Research-Experimentation-Platform-Use-Case.drawio) nguyên byte từ bản trước lần sửa diagram gần nhất; gỡ PNG được tạo trong lần sửa đó. Giữ quy tắc phong cách một trang đã được người dùng chốt và các thay đổi không liên quan.
- Thêm checklist cập nhật Use Case (đã xóa ngày 2026-11-02; xem [quy tắc Use Case](diagrams/01-use-case/rule.md)): ưu tiên, actor/quyền, ánh xạ nhãn cũ, chức năng cần bổ sung, quan hệ UML và danh sách đủ 41 UC có FE/FR theo [Report III](report/03-software-requirements-specification.md), [BRD](BRD.md), [PRD](PRD.md). Người dùng tự vẽ; không sửa requirement hoặc nội dung diagram.
- Chốt phạm vi view: 6 actor (User, Researcher, Project Manager, Reviewer, Platform Admin, AI Provider); không vẽ Persona/AI PI và tạm chưa đưa Local Node vào use case. Checklist/rule bỏ UC-08/30/31 khỏi lần vẽ này, còn 38 UC, giữ nguyên ID; kiểm tra bảng đủ 38 dòng, không còn association Persona/Local Node. Diagram và BRD/PRD/Report7 không đổi.
- Theo điều chỉnh mới của người dùng: checklist bỏ actor AI PI, giữ tên AI Provider và ba association hỗ trợ UC-19/20/25; giải thích khác biệt giữa provider, maker/guard persona và AI PI. Không chuyển quyền quyết định tạm sang provider; diagram và requirement nguồn chưa đổi.
- Đối chiếu thêm bản `xFA26SE115_Report7.md` người dùng gửi: bảng 41 UC/FE/FR khớp nguồn repo; chỉnh checklist dùng actor Persona cho maker/guard, User cho Sign in, bỏ LLM provider khỏi phương án mặc định và sửa tham chiếu validation upload về bước 2. Ghi nhận hai lỗi trình bày trong Report7 (thiếu heading UC-01 và chú thích approval `[a]` bị rơi); không sửa file Downloads hay diagram.
- Chi tiết hóa checklist thành thao tác cụ thể: 20 oval đổi tên, 21 oval thêm mới, danh sách oval/đường gốc cần xóa, bảng actor–UC cho đủ 41 UC, một generalization PM → Researcher và một include upload → validate; không đề xuất extend. Kiểm tra inventory oval khớp XML gốc, link local tồn tại và diagram không bị sửa.
- Theo yêu cầu người dùng, checklist không đề xuất actor Google/Email hoặc oval riêng cho từng phương thức đăng nhập; giữ UC-01 Sign in tổng quát, không thay đổi yêu cầu xác thực trong BRD/PRD.
- Validation: diagram khôi phục khớp byte bản sao lưu và có một page; checklist đủ 41 mã UC duy nhất; link local trong checklist và entry này tồn tại; `git diff --check` đạt. Không render lại vì sơ đồ được khôi phục nguyên bản.

## 2026-10-29 — Giữ cấu trúc Use Case một trang

- Cập nhật [quy tắc Use Case](diagrams/01-use-case/rule.md): giữ bố cục sơ đồ cũ trên một trang, không tách overview, module hoặc trang chi tiết. Quy tắc riêng này ưu tiên hơn hướng dẫn chung về tách diagram khi đông use case.
- Làm rõ phong cách theo ảnh người dùng: actor hai bên, cụm ellipse chính–phụ trong một khung dọc, nét mảnh/nền trắng; không dùng module box hay danh sách ellipse một cột. Ảnh chỉ là tham chiếu bố cục; ngữ nghĩa và quyền vẫn theo tài liệu nguồn.
- Hoàn tác bộ sơ đồ tám trang, builder và preview vừa tạo; khôi phục file editable từ bản sao lưu trước khi sửa. Không đổi requirement trong [BRD](BRD.md), [PRD](PRD.md) hay [Use Case Spec](report/03-software-requirements-specification.md).
- Validation: so sánh byte với bản sao lưu đạt; XML có đúng một page; `git diff --check` đạt. Không thay đổi nội dung hay hình học sơ đồ nên không cần render lại.

## 2026-10-29 — Hoàn tất merge Context diagram

- Hợp nhất [Context diagram](diagrams/12-context/System-Context-Diagram.drawio) (khi merge vào cấu trúc diagrams mới, file chuyển từ `diagrams/context-diagrams/AI-Research-Experimentation-Platform-Context.drawio` sang `diagrams/11-optional/`, nội dung giữ nguyên): giữ bốn trang và bố cục hiện có, cập nhật metadata nguồn theo [BRD](BRD.md), [PRD](PRD.md) và context model `diagrams/context-diagrams/context_diagram.json` (đã gỡ cùng folder cũ). Không đổi requirement hay workflow.
- Kiểm tra: builder `diagrams/context-diagrams/build_context_diagram.py` chạy thành công vào file tạm; validator báo 0 lỗi, 2 cảnh báo đường nối giao nhau (score 20); draw.io xuất PDF thành công. `tools/doclint.py` và self-test đạt; kiểm tra link local trong changelog đạt. Không thay layout thủ công bằng output của builder.

## [Unreleased]

### Added

- [deliverables/FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx): viết lại bối cảnh dự án ở I 1 Overview (câu mở đầu) và I 2 Product Background theo yêu cầu của team: sản phẩm hướng tới sinh viên và người mới muốn viết bài báo khoa học nhưng chưa biết lộ trình, xuất phát từ kinh nghiệm dự án RBL cùng cô Hương (khó khăn lớn nhất ở nghiên cứu dữ liệu dạng bảng); mục đích là bộ khung các giai đoạn nghiên cứu rõ ràng, từng bước, thay vì tự động hoá nghiên cứu cho người đã giỏi; sau đó dẫn sang hệ thống hiện tại (5 stage). Bảng BP và phần còn lại của mục 2 giữ nguyên. Nội dung ở [S1](deliverables/supplements/S1-introduction.md), thay cho mục tương ứng của `report/00` chỉ trong docx; `report/` không đổi.
  - Validation: build lại, đoạn cũ không còn trong docx; TOC 515 mục ổn định; render 236 trang, kiểm tra trực quan trang 19.
- Lõi khoa học xuyên run (quyết định của owner D1..D6, 2026-10-29; điều kiện của D1 là cổng kiểm tra, không phải thời gian còn lại). Mục đích: hệ thống là một quy trình suy luận, test và bằng chứng kiểm được, và giá trị của nó đo được bằng độ tin trên mỗi phút chú ý của con người.
  - [glossary.md](glossary.md) 1.1: Quy tắc 6 (nghĩa đã giữ chỗ của severity, calibration, forecasting); evidence e-value và evidence rows thay "e-value"; §7a mới: claim ledger, promoted, claim status, `established`, `refuted`, test stringency, forecast, forecast score, replication run, planted-truth bench, hidden-error rate, attention budget; §11 thêm tên đã bỏ "e-value" đứng một mình và "e-value ledger".
  - [BRD.md](BRD.md): §1 giá trị đo được và đích sau MVP; BO-09 thêm planted-truth bench; BR-53 làm rõ record nào vào claim ledger; BR-105 (Must: chỉ nhân giữa nhóm hàng độc lập, record đầu tiên, α là setting); BR-106..BR-110 (Should: claim status, forecast, xác suất của model không quyết định, replication run, planted-truth bench và ablation); SM-19..SM-22; §7.1 phạm vi Should và Could; hai rủi ro mới.
  - [PRD.md](PRD.md): G-12; FR-209 viết lại; FR-272, FR-273 (Must, FE-09); FE-20 mới (Should) với FR-274..FR-287; danh sách Could sau MVP không có FR.
  - [architecture.md](architecture.md): S15; AI PI đọc claim ledger; runtime view 6.h (vòng suy luận, test, bằng chứng); ADR-09 dùng evidence e-value; ADR-19 (evidence e-value chỉ nhân giữa nhóm hàng độc lập); ADR-20 (claim status là mức claim ceiling xuyên run).
  - [traceability.md](traceability.md): Matrix A, B, D, E; số đếm 110 BR, 287 FR (256 Must, 25 Should, 6 Could); gap G8: FR-272..FR-287 và BR-105..BR-110 chưa có UC và TC.
  - [Report I](report/00-front-and-I-introduction.md): FE-20 trong bảng feature; §6.3 Future Work. [Report IV](report/04-software-design-document.md): ADR-09 viết lại, ADR-19, ADR-20. [Report III](report/03-software-requirements-specification.md) và [Report V](report/05-software-testing-documentation.md): FR-209, BR-53 và luồng lane E dùng evidence e-value và claim ledger; UC và TC cho FR mới chưa viết (G8).
  - Không đổi: MVP vẫn là FE-01..FE-15 và FE-17; diagram trong `diagrams/` không đổi. [Report7.docx](deliverables/FA26SE115_Report7.docx) chưa được cập nhật theo các thay đổi của `report/` trong đợt này.
  - Validation: `python -I tools/doclint.py` (0 lỗi); `git diff --check` sạch; số BR, FR và priority đếm lại bằng script từ BRD §8 và PRD §8 (cùng script cho lại 104 BR, 271 FR, 254 Must trên bản trước).

- Khôi phục 5 diagram editable đã bị xoá trong [commit 151edf99](https://github.com/openai-scientist/capstone-project-docs/commit/151edf99e173c75ffc9433ed2c938ff15bcd3504) vào `diagrams/11-optional/`: [Activity](diagrams/11-optional/AI-Research-Experimentation-Platform-Activity-Main-Flows.drawio), [Context](diagrams/11-optional/AI-Research-Experimentation-Platform-Context.drawio), [ERD](diagrams/11-optional/AI-Research-Experimentation-Platform-ERD.drawio), [Sequence](diagrams/11-optional/AI-Research-Experimentation-Platform-Main-Flows-Sequence.drawio) và [Use Case](diagrams/01-use-case/AI-Research-Experimentation-Platform-Use-Case.drawio). Nội dung nghiệp vụ, requirement và workflow không đổi; BRD, PRD và Use Case Spec không cần cập nhật.
  - Validation: `xmllint --noout` đạt trên cả 5 file; `git diff --check` và kiểm tra whitespace cho các file mới đạt.

- [deliverables/FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx): lấp các mục chữ còn trống của Report III và IV; trong I–V chỉ còn ô diagram. Nội dung lấy từ code web app, backend và database script, viết ở [S3](deliverables/supplements/S3-requirements.md) và [S4](deliverables/supplements/S4-design.md); `report/` không đổi.
  - III: câu dẫn 2.2 và 3.; 3.1.2 Screen Descriptions; 3.1.3 Screen Authorization; 3.1.4 Non-Screen Functions; 3.1.5 Entity Descriptions; mô tả 63 chức năng ở 3.2–3.9; NFR chia theo thuộc tính ở 4.2.1–4.2.6.
  - IV 2.2.1–2.2.40: mô tả từng bảng sinh bằng [describe_tables.py](deliverables/database/describe_tables.py) từ [database script](deliverables/database/FA26SE115_database-script.sql).
  - Validation: placeholder giảm từ 249 xuống 136 (III 1 và IV 69 là ô diagram, VI 66); dòng leader chưa đặt chỉ là 6 dòng mở đầu supplement; TOC 515 mục ổn định; render 236 trang, kiểm tra trực quan trang 62 và 141.

- [deliverables/FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx): mục I 3 Existing Systems dùng heading của leader thay cho KNIME/Orange của khung mẫu (3.1 Jupyter, 3.2 The AI Scientist, 3.3 AI co-scientist, 3.4 data-to-paper, 3.5 Kosmos, 3.6 Comparison and Research Gap); mỗi hệ thống nằm đúng heading, không còn placeholder ở Report I. `report/` không đổi.
  - Validation: build lại 360 heading; dòng leader chưa đặt chỉ còn 4 dòng mở đầu của supplement (như trước); TOC 515 mục ổn định; render 214 trang, kiểm tra trực quan trang 21.

- [Conceptual ERD](diagrams/03-conceptual-erd/Entity-Relationship-Diagram-Conceptual.drawio): 30 entity, 51 quan hệ, sinh bằng [build_erd.py](diagrams/03-conceptual-erd/build_erd.py) từ [database script](deliverables/database/FA26SE115_database-script.sql). Entity là bảng nghiệp vụ, đặt tên danh từ số ít PascalCase; bỏ 11 bảng kỹ thuật và các FK chỉ ghi người tạo/sửa/xác nhận. Bản số Crow's Foot suy từ FK (NOT NULL, FK là PK). [rule.md](diagrams/03-conceptual-erd/rule.md) cập nhật theo: nguồn entity, cách đặt tên, cách suy bản số, bố cục. Không đổi BRD/PRD/Use Case Spec vì không đổi requirement. Team chốt ERD theo database script; [review2-gaps.md](review2-gaps.md) ghi phần IV 2.1 cần leader cập nhật cho khớp.
  - Mọi entity cùng kích thước; đường nối do builder định tuyến trên lưới 20 px, không đường nào đi chung đoạn hoặc cắt qua entity.
  - Validation: builder kiểm tra bảng khớp layout và mọi quan hệ có động từ; draw.io CLI xuất PNG thành công; kiểm tra trực quan: không đường cắt qua entity, không nhãn chồng nhau.

### Changed

- [diagrams/03-conceptual-erd](diagrams/03-conceptual-erd/rule.md) (đổi tên từ `03-logical-erd`): team chốt vẽ ERD mức conceptual. Rule mới: entity chỉ ghi tên, quan hệ có tên và bản số Crow's Foot hai đầu, cho phép nhiều-nhiều trực tiếp, cấm thuộc tính/khoá/kiểu dữ liệu và entity kỹ thuật; ghi chú độ lệch với chữ "Logical ERD" của hướng dẫn Review 2. Cập nhật [README](diagrams/README.md) và [06-database](diagrams/06-database/rule.md).
- [deliverables/FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx): bổ sung các mục Review 2 yêu cầu mà `report/` chưa có, nội dung lấy từ code `logos` và `ai-research-platform-fe` (ngày 2026-10-29), viết ở [deliverables/supplements/](deliverables/supplements/S4-design.md); `report/` không đổi.
  - II 6.2: repository, branch rules, Conventional Commits, CI của từng repo ([S2](deliverables/supplements/S2-project-management.md)); trả lời open item O-7.
  - IV 1.1: Technology Declaration (stack kèm version từ lock file, dịch vụ bên thứ ba với mục đích và dữ liệu gửi đi, AI tools) và Environments, Deployment and Rollback ([S4](deliverables/supplements/S4-design.md)).
  - IV 2.2: Database Script, kèm [database script](deliverables/database/FA26SE115_database-script.sql) sinh bằng cách chạy migration Alembic tới `20261022_0048` trên PostgreSQL 16 rồi `pg_dump --schema-only` (41 bảng, không dữ liệu).
  - V 4.2: thêm trường Execution (Automated/Manual theo level và method ở V 2.1) và Actual result cho 60 test case.
  - [review2-gaps.md](review2-gaps.md): các mục còn cần leader quyết định (workflow, state entity, ERD lệch script, staging, KNIME/Orange trong khung mẫu).
  - Validation: build lại theo khung 358 heading; 0 dòng nội dung leader bị sót; TOC 513 mục ổn định; field 514/514; render 214 trang và kiểm tra trực quan trang mới.
- [diagrams/](diagrams/README.md): dựng lại cấu trúc folder cho draw.io theo bộ diagram đã chốt (SEP490 template và hướng dẫn Review 2): `01-use-case` đến `10-activity` và `11-optional`, README có bảng folder, vị trí trong report, checklist tên file và quy tắc chung (file, frame UML, font, màu, export PNG). Mỗi folder có `rule.md` quy định ký hiệu, bố cục, điều cấm và checklist theo chuẩn: UML 2.5.1 (use case, class, sequence, state machine, activity, package, deployment), Crow's Foot (logical ERD, database), C4 (system overview, context), BPMN 2.0 (business process), mẫu SEP490 và hướng dẫn Review 2. Đã đối chiếu với nguồn online (OMG UML 2.5.1 và issue UMLR-670, Ambler *Elements of UML 2.0 Style*/agilemodeling.com, uml-diagrams.org, c4model.com, Camunda BPMN naming, draw.io crow's foot), sửa lại frame kind, hướng include/extend, quy ước tên (event thì quá khứ, guard không trùng, `name : Class`, reply chỉ khi cần, `[Container: tech]`, legend C4) và thêm mục Nguồn cho từng rule; 24 link nguồn đã kiểm tra trả về HTTP 200. Các folder diagram cũ (activity, context, erd, sequence, usecase) đã được dọn trước đó vì stale so với v3; link tới các file này trong các entry cũ đổi thành đường dẫn dạng text.
- [deliverables/FA26SE115_Report7.docx](deliverables/FA26SE115_Report7.docx) (bản track cho cả team; bản làm việc local vẫn ở `docs/1.2/report/`): dựng lại nội dung từ `report/00`–`06` nhưng **giữ nguyên khung Table of Contents của mẫu báo cáo đồ án** (358 heading cấp 1–4 cũ, đúng tên và thứ tự), cùng trang bìa và định dạng heading, bảng, bullet, ô ảnh, caption của bản docx cũ.
  - Nội dung leader được đặt vào heading cũ tương ứng theo một bảng ánh xạ, chữ giữ nguyên; heading con của markdown chuyển thành đoạn in đậm. Ví dụ: UC-01..41 vào III 2.2.2 Descriptions; FE-xx vào các nhóm III 3.2–3.9; Data Design vào IV 2. Database Design; Quality Scenarios, Risks and Technical Debt vào IV 1.1; các how-to Diátaxis vào nhóm User Manual tương ứng. Mục leader không có chỗ riêng trong khung cũ (Re-plan, Scope change log, Hand-off objects, Test risks, Users and Actors, các hệ thống AI Scientist/co-scientist/data-to-paper/Kosmos) được gộp vào heading gần nhất. Đã kiểm tra: 0 dòng nội dung leader bị bỏ sót (trừ các mục "Open items" nội bộ).
  - 259 heading của khung mẫu chưa có nội dung tương ứng trong `report/` (ví dụ KNIME, Orange, từng chức năng/sequence diagram cũ, Table Details từng bảng, Screens Flow) được giữ, kèm dòng `[CONTENT TO BE ADDED — …]`; 158 ô `[IMAGE TO BE ADDED — …]` cho hình theo khung cũ và hình của leader.
  - Caption hình và nội dung ô ảnh dùng tên diagram chuẩn BA/UML để người chuẩn bị biết cần vẽ gì: System Context Diagram, Use Case Diagram, Component, Deployment, Package Diagram, ERD, Screen Flow Diagram, `Class Diagram – <nhóm>`, `Sequence Diagram – <use case>`, `State Machine Diagram – <đối tượng>`, `Activity Diagram – <quy trình>`, `UI Screen – <chức năng>`. Chỉ đổi trong docx, `report/` giữ tên gốc.
  - Bộ sơ đồ đối chiếu hướng dẫn Review 2 (`docs/example/SWP490_R2_Huong-dan-chuan-bi-Review-2_1.pdf`, không còn trong repository) và report mẫu SEP490 (`docs/example/1_SEP490`, `docs/example/2_SEP490`). 14 ô ảnh đánh dấu "REQUIRED – Review 2": System Overview, Logical ERD, State machine cho Research Run, Hand-off Object, Project, Local Node, Dossier, Decision Item, và Activity diagram cho 5 luồng chính. 75 ô ảnh đánh dấu "REQUIRED – SEP490 template": Use Case, Screen Flow, Database Diagram (IV 2.2), Package, Class diagram theo feature, Sequence diagram. IV-2 đổi thành System Overview Diagram, IV-6 đổi thành Activity Diagram. Các ô State Diagram của khung mẫu mà nhóm không có thực thể có vòng đời thì ghi chú, không đặt ô ảnh.
  - TOC có link, gồm Heading 1–4 và caption hình (513 mục), số trang lấy từ bản render và đã ổn định; footer đổi sang "OpenAI-Scientist".
  - Không sửa file nào trong `report/`.
  - Validation: kiểm tra phủ nội dung 0 dòng thiếu; render bằng LibreOffice field TOC cân bằng (514 begin/514 end), kiểm tra trực quan trang TOC.

- Tên hệ thống: "AI Research Experimentation Platform" đổi thành **OpenAI-Scientist** (theo tên organization) trong `report/`, [glossary.md](glossary.md), [BRD.md](BRD.md), [PRD.md](PRD.md), [architecture.md](architecture.md), [README.md](README.md) và [traceability.md](traceability.md). Tên đề tài đã đăng ký giữ nguyên trên trang bìa. Các thuật ngữ thành phần Platform, engine và Local Node không đổi. Diagram chưa đổi tên (vẫn stale).
- `report/`: biên tập giọng văn để bỏ dấu hiệu văn bản máy viết, gồm đối lập giả, câu chốt, gạch ngang, chữ đậm trang trí và tự mô tả tài liệu. Nội dung, ID và bảng giữ nguyên.
- `report/`: biên tập lần hai về giọng văn, thuật ngữ, phạm vi và tính nhất quán theo một style sheet chung (tên vai trò, giá trị trong code span, "sign in", "dataset", không gạch ngang trong văn xuôi). ID và số dòng bảng giữ nguyên.
- FE-04 đổi tên thành "Research case and run management" trong [PRD.md](PRD.md), [traceability.md](traceability.md) và `report/`.
- Bench: khả năng của bench (seeded-flaw bench, red-team catalogue, đo precision của persona; FR-77, FR-135..FR-137) là Must. Chạy một đợt đánh giá đầy đủ là Should, chạy theo yêu cầu, không thuộc tiêu chí release MVP; SM-17 và SM-18 đo khi đợt đó chạy ([PRD.md](PRD.md) §11.2, [Report II](report/02-project-management-plan.md), [Report V](report/05-software-testing-documentation.md)).
- Ranh giới AutoML: BC-C20 và BC-R20 là chủ đề nghiên cứu của user dưới `method_comparison` (FE-19, Should). Non-goal chỉ loại việc đánh giá chính OpenAI-Scientist so với AutoML hoặc agent tổng quát ([BRD.md](BRD.md) §7.2, [PRD.md](PRD.md) §3 và §11.2.1, [Report I](report/00-front-and-I-introduction.md) EX-09).
- Huỷ run được từ mọi state trừ `ended` (BR-77, [architecture.md](architecture.md), [glossary.md](glossary.md)).
- BR-93, BR-96, BR-98 và các FR Must có hành vi `method_comparison` chỉ giữ phần MVP; phần `method_comparison` ghi "khi FE-19 có, sau MVP". FR-194 chuyển sang FE-19, Should.
- [Report II](report/02-project-management-plan.md): RACI theo R/A/C/I chuẩn; rủi ro 22 viết lại, bỏ tham chiếu ADR-16 và R-11 (không có trong Report IV).
- [Report I](report/00-front-and-I-introduction.md) §3: viết lại phần hệ thống hiện có. Giữ Jupyter làm mốc; bỏ KNIME và Orange; thêm The AI Scientist (Sakana AI), AI co-scientist (Google), data-to-paper (Technion) và Kosmos (Edison Scientific) theo trang và bài báo gốc của từng hệ thống; thêm bảng so sánh §3.6. Đánh lại số Table 2 đến Table 4. Review scope so với các hệ thống này: giữ nguyên MVP và claim type `causal`.
- Danh mục BC: ca FE-09 của đợt 1 (BC-C01, BC-C05; TC-62, TC-63) giữ Must; ca FE-09 từ đợt 2 trở đi và TC-65 đến TC-73 thành Should, chạy theo yêu cầu cùng đợt đánh giá bench ([PRD.md](PRD.md) §11.2.1, [Report V](report/05-software-testing-documentation.md)).
- Đóng câu hỏi mở bằng giá trị đề xuất: SM-02 (trung vị ≤ 15 question và ≤ 24 giờ bị chặn mỗi run, overturn rate ≤ 10% mỗi action type, tính trên run `milestones` trong tháng), SM-17 ≥ 90%, SM-18 = 100%, SR-06 mặc định 3 secondary, SR-08 mặc định 7 ngày và nhắc trước 24 giờ, SR-02 mặc định 1 GB mỗi file, NFR-06 đo trên cả tháng lịch ([BRD.md](BRD.md), [PRD.md](PRD.md), [architecture.md](architecture.md) QS-13/QS-14, `report/`).

### Removed

- Hai file tạm của draw.io trong `diagrams/context-diagrams/`; [.gitignore](.gitignore) bỏ qua mẫu `.$*.bkp` và `.$*.dtmp`.

### Added

- Hạn chờ của item pinned: BR-104, FR-263..FR-266, SR-08, MSG-59, MSG-60, TC-99, TC-100, QS-15. Hạn chờ là setting của project. Trước hạn, hệ thống nhắc Researcher đã tạo run và Project Manager. Hết hạn, run kết thúc `ended(with_gaps)`; item đóng mà không có câu trả lời, không ai quyết thay user. `with_gaps` có ba nguyên nhân (FR-262, BR-14).
- FR-267..FR-269: phần `method_comparison` tách khỏi FR Must (Should, FE-19). FR-270, FR-271: luật của review loop, gồm finding chặn mới trên field không đổi chỉ hợp lệ khi bằng chứng là fact mới tính.
- MSG-61: vi phạm thứ tự pipeline. TC-101 (Must): kiểm tra khả năng của seeded-flaw bench trên tập case tối thiểu.
- [glossary.md](glossary.md): Pinned wait deadline, Web app, Holm correction, Gatekeeping, Implanted effect, Clean permutation check, Candidate cap per round, Probe budget, Known risk; AI PI là connector persona, đóng vai secondary actor.

### Fixed

- [Report V](report/05-software-testing-documentation.md): FR-135..FR-137 (Must) trước chỉ có TC-58 (Should); nay có TC-101. [traceability.md](traceability.md) cập nhật BR-40, BR-100 và số TC (101).
- [Report VI](report/06-release-package-and-user-guides.md): sửa tham chiếu MSG-51 và MSG-25.

Validation: `python -I tools/doclint.py` (13 file, 0 lỗi), `--self-test` đạt, `git diff --check` sạch; script kiểm tra: 271/271 FR có UC trong Report III và có TC trong Report V, mọi TC được dẫn đều tồn tại, mọi ID BR/UC/MSG/SR/CR/QS/ADR/NFR/FE/SM trong `report/` có trong nguồn.

## [2026-10-29] — Giai đoạn C: Report 7 bằng tiếng Anh và dọn dẹp tài liệu cũ

### Added

- `report/`: bản staging tiếng Anh của Report 7, một file cho mỗi mục La Mã, dẫn xuất từ BRD, PRD, architecture và glossary; không gắn với trạng thái triển khai, không chứa thông tin nội bộ, không có diagram.
  - [I. Project Introduction](report/00-front-and-I-introduction.md), kèm front matter.
  - [II. Project Management Plan](report/02-project-management-plan.md): baseline gốc, re-plan, scope change log.
  - [III. SRS](report/03-software-requirements-specification.md) theo ISO/IEC/IEEE 29148: UC-01..UC-41, SR-01..SR-07, CR-01..CR-06, MSG-01..MSG-55; phủ 145/145 FR.
  - [IV. SDD](report/04-software-design-document.md) theo các viewpoint của IEEE 1016; data model chỉ ở mức logic.
  - [V. Testing](report/05-software-testing-documentation.md) theo ISO/IEC/IEEE 29119-3 bản rút gọn: TC-01..TC-94; mọi FR, NFR và BC đều có test case; trạng thái "Not run".
  - [VI. Release Package & User Guides](report/06-release-package-and-user-guides.md) theo Diátaxis.
  - Mỗi mục có phần "Open items" ghi những gì nguồn chưa định nghĩa.
- [README.md](README.md): thêm ID `CR-`.

### Changed

- Đổi tên file `AI-Research-Experimentation-Platform-BRD-v1.8-DRAFT.md` → [BRD.md](BRD.md) và `AI-Research-Experimentation-Platform-PRD-v1.7-DRAFT.md` → [PRD.md](PRD.md), vì số phiên bản trong tên file sai với nội dung v3.0. Đã sửa link trong mọi tài liệu và trong source của context diagram.
- [tools/doclint.py](tools/doclint.py): danh sách mặc định gồm BRD.md, PRD.md và `report/*.md`.
- [changelog.md](changelog.md): chuẩn hoá theo Keep a Changelog; bỏ đường dẫn code, repo khác, commit và tên tài liệu nội bộ.

### Fixed

- Sửa sau review độc lập (27 finding: 3 High, 10 Medium, 14 Low; theo luật tài liệu đứng trước thắng):
  - Item pinned đang chờ giữ run ở `waiting(decision)`. Run chỉ `ended(with_gaps)` khi hết token budget hoặc khi item `spending` quá hạn (FR-262). State model có thêm lối ra từ `waiting` và lối huỷ từ mọi state.
  - Floor của `acceptance` là `auto`. Mức trần chi tiêu là giới hạn tiền, không phải floor (BR-61, FR-92). Bảng level theo preset thành FR-147..FR-150.
  - Decision inbox có tám loại item, thêm `spending`.
  - Cardinality: Run 1 – 0..N Lock và 1 – 0..N Dossier version.
  - Cột nguồn của NFR chỉ còn BO/BR/SM. NFR-03, NFR-06, NFR-15 viết lại cho kiểm được. FR-113 thành dạng tuỳ chọn. Cột BR của bảng FE tính lại.
  - Persona có ba loại (maker, guard, connector), mỗi tên có một dòng trong glossary. Bỏ "đóng run".
  - Report: bỏ dẫn mục của tài liệu nội bộ, tên vendor/framework và ghi chú biên tập; sửa tham chiếu Open item, MSG-31, MSG-44, TC-01, TC-57..61, TC-90.
  - doclint: chỉ miễn trừ đúng heading lịch sử; bỏ miễn trừ cho dòng có "→"; thêm self-test.
- Đăng nhập bằng tài khoản Google: thêm BR-103, FR-146, MSG-56..MSG-58, TC-95..TC-98.
- Tách FR gộp nhiều yêu cầu: 111 FR mới (FR-151..FR-261). Phần đầu giữ ID cũ. Tổng 262 FR: 249 Must, 7 Should, 6 Could.
- [traceability.md](traceability.md): điền cột UC và TC cho cả 103 BR. 262/262 FR có UC và TC. Đóng gap G6.

### Removed

- Ảnh sơ đồ end-to-end cũ ở repo root: mô tả luồng có Decision Gate của bản BRD/PRD trước, mâu thuẫn với v3.0.

Kiểm tra (sau vòng sửa): doclint trên 13 file mặc định cho 0 lỗi, 0 cảnh báo; `--self-test` đạt 15 case; quét từ khoá rò rỉ nội bộ trên `report/` không có kết quả; mọi ID mà Report dẫn tới đều có ở nguồn hoặc ở Report III; `git diff --check` sạch. Diagram vẫn stale.

## [2026-10-29] — Giai đoạn B: BRD, PRD, architecture v3.0, lớp kiểm soát dữ liệu bảng, tài liệu độc lập

### Added

- [traceability.md](traceability.md): ma trận BO → BR, BR → FE → FR, NFR → BO/BR/QS, ADR → BR/FR, FE/SM; bảng coverage và gap.
- [id-mapping.md](id-mapping.md): ánh xạ ID cũ → v3.0 cho BRD, PRD, architecture (chuyển từ Appendix A của từng tài liệu).
- [tools/doclint.py](tools/doclint.py): kiểm link, anchor, tên đã bỏ, dấu hiệu gắn với code và dẫn nguồn quyết định; có `--self-test`.
- [glossary.md](glossary.md): thuật ngữ dữ liệu bảng (task family, research pattern, prefilter, dataset shift, pipeline order, evidence family, method comparison, red-team catalogue, benchmark case).
- Benchmark case catalogue `BC-*` (60 case) ở PRD §11.2.1, gắn priority theo FE.
- Claim type method comparison (pattern G–J, FE-19, Should, sau MVP); upload nhận Parquet.

### Changed

- [BRD](BRD.md) v3.0: đánh số lại BP, BO, SM, BR (BR-01..BR-102, SM-01..SM-18); cột nguồn của BR chỉ còn BO.
- [PRD](PRD.md) v3.0: FE-01..FE-19 (FE-16 deprecated), FR-01..FR-145, NFR-01..NFR-31, journey J1–J7; cột nguồn của FR chỉ còn BR.
- [architecture.md](architecture.md) v3.0 theo arc42: logical data model, runtime view, ADR-01..ADR-18, quality scenario, risk.
- [README.md](README.md): nguyên tắc "tài liệu định nghĩa hệ thống"; thêm `BC` vào bảng ID; thêm id-mapping và traceability vào bộ tài liệu.
- Hành vi đích theo thiết kế đích mới: run state thêm `ended(cancelled)`; item `spending` hết hạn thì `with_gaps`; Admin chỉ thấy metadata; Dossier chỉ tạo khi PaperPack accepted và version mới cần duyệt lại; Project Manager có mọi quyền nghiên cứu của Researcher; Researcher trả lời release review; thông báo ngoài cho item pinned và `spending`; dataset stage được tìm dataset public; xác nhận cấu trúc dữ liệu là action pinned; thu hồi rule Local Node; duyệt ngưỡng NFR.
- MVP = FE-01..FE-15 + FE-17; UI sản phẩm chỉ tiếng Anh.
- Dữ liệu bảng: thêm lớp kiểm soát (task family, panel, dataset shift, pipeline order, leakage, prefilter, hypothesis testability, evidence family, red-team catalogue, scorecard SM-17/SM-18), dựa trên tài liệu tham khảo về dữ liệu bảng; claim type method comparison là thay đổi có chủ đích so với thiết kế đích.
- Tài liệu độc lập: bỏ dẫn nguồn quyết định; truy vết chỉ lên ID cha; ánh xạ ID cũ gom vào id-mapping.md; tài liệu nội bộ viết tiếng Việt, chỉ `report/` viết tiếng Anh.
- Bỏ Appendix B "thay đổi so với v2.2" của BRD và PRD; lịch sử nằm ở changelog.

### Removed

- `specs/` (gap analysis, SRS, SDD, design brief): bản nháp chưa từng commit, đã gộp vào BRD, PRD, architecture.

Kiểm tra: doclint 7 file mặc định 0 lỗi, 0 cảnh báo, `--self-test` đạt; 102 BR đều có trong Matrix B; 145 FR đều có trong traceability, không FR nào thiếu BR nguồn; tập ID trước và sau lượt làm độc lập giống nhau; `git diff --check` sạch. Diagram trong `diagrams/` chưa cập nhật (stale theo kế hoạch).

## [2026-10-29] — Giai đoạn A: glossary duy nhất và chuẩn tài liệu

### Added

- [glossary.md](glossary.md): nguồn thuật ngữ duy nhất, 10 nhóm (actor, project và dữ liệu, run, harness và kiểm soát, review độc lập, hand-off object, execution, paper, Local Node, quản trị kết quả) và bảng **tên đã bỏ** (mode light/auto, gate, send-back, Research Brief/Verify, HGAR, Writing AIF, pipeline `default`, runner + Docker).

### Changed

- [README.md](README.md): thay dòng tiêu đề bằng chuẩn tài liệu: bộ tài liệu và thứ tự dẫn xuất (glossary → BRD → PRD → architecture → Report); mức chi tiết độc lập với code; tách nội dung bền và hay đổi; quy ước ID vĩnh viễn và deprecated; chuẩn theo loại tài liệu; văn phong ASD-STE100; trạng thái stale của `diagrams/`.
- Hành vi đích: preset theo stage + presence thay mode; decision inbox có overturn; review loop bắt buộc; dataset không bắt buộc khi bắt đầu run; một run active mỗi project; Reviewer duyệt Dossier; Platform chỉ version/hash/duyệt Dossier; HGAR tan vào execution; JFE là Could.
- Tài liệu ở mức khái niệm, không route/HTTP/kiểu cột. Paper stage theo thiết kế đích, chờ tài liệu writing.
- Diagram đánh dấu stale, cập nhật ở đợt riêng. BRD, PRD, architecture chưa sửa (giai đoạn B).

Kiểm tra: đối chiếu glossary với thiết kế đích và actor với BRD §6; kiểm stale của diagram; kiểm link nội bộ và `git diff --check`. Chuẩn tham chiếu: [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html), [IEEE 1016-2009](https://standards.ieee.org/ieee/1016/4502/), [ISO/IEC/IEEE 29119-3](https://www.iso.org/standard/79429.html), [arc42](https://arc42.org/), [ADR](https://adr.github.io/), [Diátaxis](https://diataxis.fr/), [ASD-STE100](https://www.asd-ste100.org/).

## [2026-10-28] — Chuẩn hoá tên entity và quy ước Crow's Foot của ERD

### Changed

- ERD editable (`diagrams/erd/AI-Research-Experimentation-Platform-ERD.drawio`) và model (`diagrams/erd/platform_erd.json`): dùng 40 danh từ số ít PascalCase làm tên hiển thị (`User`, `Project`, `DatasetVersion`, `PlatformAdminGrant`, `TokenUsageEntry`...); bảng mapping trong README (`diagrams/erd/README.md`) giữ liên kết 1:1 về 40 bảng gốc.
- Nhãn quan hệ là cụm động từ đọc từ parent sang child, là association dữ liệu chứ không phải flow. `ProjectMembership` là associative entity, không thêm đường N:M trùng giữa User và Project.
- Builder/validator (`diagrams/erd/build_platform_erd.py`): nét liền cho 3 quan hệ identifying, nét đứt cho 67 quan hệ non-identifying (biến thể IE ghi trong legend). Optionality/cardinality ở hai đầu nối, dựa trên constraint của schema.
- Mức chi tiết là entity-relationship overview, ẩn attributes theo mẫu report; không gọi là logical/physical model đầy đủ. Giữ 40 entity, 70 FK (54 hiển thị mặc định, 16 provenance trong layer bật được).
- Không đổi requirement, actor, scope, workflow hay schema; BRD/PRD không cần cập nhật.

Kiểm tra: regenerate và `--check` đạt (40 tên duy nhất, 70 FK, cardinality, identifying stroke, routing, rebuild khớp byte); export bằng draw.io và xem hình render; kiểm tra link và `git diff --check`. Nguồn quy tắc đặt tên: [ER/Studio](https://docwiki.embarcadero.com/ERStudioDA/193/en/Object_Name_Rules), [Microsoft Crow's Foot](https://support.microsoft.com/en-gb/visio/create-a-diagram-with-crow-s-foot-database-notation), [draw.io Crow's Foot](https://www.drawio.com/docs/tutorials/crows-foot-notation/); chi tiết ở ERD README (`diagrams/erd/README.md`).

## [2026-10-28] — ERD editable cho Report 7 mục III 3.1.5

### Added

- Report 7 ERD (`diagrams/erd/AI-Research-Experimentation-Platform-ERD.drawio`): 40 entity, 70 quan hệ FK theo schema Platform; ô chỉ ghi tên entity, đường nối có tên quan hệ và Crow's Foot; không liệt kê cột/PK/FK ở mức conceptual.
- ERD model (`diagrams/erd/platform_erd.json`), builder/validator (`diagrams/erd/build_platform_erd.py`), hướng dẫn (`diagrams/erd/README.md`): sinh từ metadata của schema, xác minh nullable/unique/PK/CHECK; 54 quan hệ chính hiển thị mặc định, 16 quan hệ provenance trong layer ẩn.
- Cardinality xét cả constraint kết hợp (OTP một purpose cùng unique theo user và purpose; settings là singleton). Không suy diễn FK từ JSON, tham chiếu đa hình hoặc context ID của monitoring/audit.

### Changed

- Ba ERD cũ đã xoá khỏi working tree trước task được giữ nguyên; link lịch sử tới chúng đổi thành tên file ghi rõ đã xoá, kèm link tới bộ ERD hiện tại.
- Không đổi requirement, scope, actor hay workflow; BRD/PRD không cần sửa.

Kiểm tra: build và `--check` đạt (40 entity, 70 FK, cardinality khớp, không chồng entity/nhãn, không đường xuyên entity, rebuild khớp byte); export draw.io và xem hình render; `git diff --check` sạch.

## [2026-10-28] — Bổ sung phạm vi JFE và Writing AIF vào BRD/PRD

### Changed

- [BRD v2.2 Draft](BRD.md): bổ sung business problems/objectives/metrics, stakeholder, scope JFE/Writing, BR-47–BR-61, business rules, phụ thuộc và rủi ro về corpus rights/claim fidelity.
- [PRD v2.2 Draft](PRD.md): bổ sung JFE/Writing vào bảng users/permissions, flow dạng bước, PR-38–PR-52, bảng data/artifact và non-functional requirements.
- JFE/Writing viết dưới dạng yêu cầu nghiệp vụ/sản phẩm và tiêu chí nghiệm thu, không ghi trạng thái triển khai. Giữ khung và số thứ tự có sẵn; giữ phạm vi tabular/FE-16.

Kiểm tra: 61 BR / 52 PR có ID duy nhất, liên tục; đủ flow journal → corpus → phân tích → profile, và evidence → lập luận → drafting → review/export; link, anchor, code fence và `git diff --check` đạt. Không chạy test hay generator vì chỉ đổi Markdown.

## [2026-10-28] — Đồng bộ BRD/PRD/architecture với contract hiện hành và hướng tabular

### Changed

- [BRD](BRD.md): bổ sung scope tabular, data-card boundary, năm loại cấu trúc dữ liệu, split-policy roadmap FE-16 và business requirements cho protocol freeze/execution/evidence.
- [PRD](PRD.md): đồng bộ research case, case amendment/charter, dataset format/limit, split hiện tại, validator của analysis plan và release status.
- [architecture](architecture.md): đồng bộ package ownership, pipeline, engine contract, hành vi dataset/hypothesis/experiment-design, PI authority, ranh giới frontend/platform và deployment settings.
- Ba tài liệu ghi rõ năng lực hiện tại dừng ở reviewed/locked plan; structure-aware split, sandbox execution, statistical result/verdict/dossier là increment kế tiếp (FE-16).
- Không sửa code, frontend hay diagram. Một số diagram lịch sử vẫn mô tả execution/Popper target; không dùng làm nguồn, cần migration riêng.

Kiểm tra: đối chiếu source và tài liệu tham khảo về dữ liệu bảng; kiểm link/cross-reference (link active trỏ tới file hiện hữu); `git diff --check` đạt. Không chạy test hay render diagram.

## [2026-10-27] — Định hướng lại phiếu đăng ký và report sang dữ liệu dạng bảng

### Changed

- Phiếu đăng ký (file local, không track): giữ định dạng, thông tin chung và tên đề tài; viết lại mục 3 và 4 theo hướng AI Scientist trên dữ liệu bảng do người dùng cung cấp. Bỏ hướng CRISP-DM và phạm vi ML/SE cũ.
- Liệt kê 5 kiểu cấu trúc dữ liệu kèm split policy: quan sát độc lập, có cấu trúc nhóm, theo thời gian, panel/longitudinal, cấu trúc đặc biệt cần adapter hoặc split policy riêng.
- Cập nhật functional/non-functional requirements, deliverables, task packages, research problems/questions/methodology theo hướng HGAR (protocol freeze, human gates, scientific reviewer).
- Report 7 (file local, không track): định vị lại theo dữ liệu bảng, giữ tên đề tài và phần mô tả hệ thống đã code. Viết lại Overview, Product Background, Existing Systems (thêm hàng Data structure, Leakage control), Business Opportunity, Vision, Scope; thêm FE-16 (increment kế tiếp), sửa LI-01, thêm EX-11, EX-12; thêm đoạn mở đầu cho 3.4 Data Management và NFR 4.2.6 Scientific Validity; dựng lại TOC (159 trang).
- BRD/PRD/architecture chưa sửa; cần đồng bộ hướng tabular và FE-16 ở đợt sau.

Kiểm tra: render phiếu (6 trang) và kiểm tra trực quan; `git diff --check` sạch.

## [2026-10-23] — Xoá các tài liệu handoff đã cũ

### Removed

- Ba handoff tạm (topic → hypothesis cho BE, cho engine, và event stream): hệ thống đã code xong. Contract hiện hành nằm trong [PRD](PRD.md) và [architecture](architecture.md).

### Fixed

- Link tới ba file đã xoá ở entry cũ đổi thành tên file kèm ghi chú "đã xoá". BRD/PRD không cần sửa vì không còn tham chiếu.

Kiểm tra: không còn link tới file đã xoá; `git diff --check` sạch.

## [2026-10-23] — Dựng lại Report 7 theo report mẫu và hệ thống đã code

### Changed

- Report 7 (file local, không track): dựng lại theo cấu trúc report mẫu gồm II. Project Management Plan, III. SRS, IV. SDD, V. Testing, VI. Release Package & User Guides, lấy nội dung từ [BRD](BRD.md), [PRD](PRD.md), [architecture](architecture.md) và hệ thống đã code.
- Phần đầu (bìa, Acknowledgement, Definition and Acronyms, I. Project Introduction) giữ chữ, chỉ trình bày lại theo report mẫu.
- Mục III có 62 đặc tả chức năng (33 mục viết mới từ các API của Platform, gồm quyền, business rule, mã lỗi); thêm use case Transfer Ownership, Delete Project, Configure Project Settings; Application Messages List có 135 mã lỗi.
- Mục IV: bảng PK/FK và bảng cột cho 40 bảng (421 cột); mỗi sequence diagram ghi API gọi và luồng chính. Mục V: số test case theo khu vực và kết quả chạy 2026-10-23 (4.063 passed, 9 failed, 53 skipped), Defect Report liệt kê 9 test fail. Mục VI: User Manual theo từng chức năng.
- Gộp Table of Figures vào một Table of Contents có hyperlink; ô ảnh và số liệu còn thiếu đánh dấu highlight vàng.

### Fixed

- Thời hạn lời mời theo cấu hình (mặc định 7 ngày, trần 720 giờ) thay vì 24 giờ; owner có thể xoá hẳn project. Hai điểm này cần đối chiếu lại trong BRD/PRD ở đợt sau.

Kiểm tra: render 159 trang; 632 mục TOC/hình đều có số trang ổn định qua hai lần render; `git diff --check` sạch.

## [2026-10-23] — Viết lại BRD, PRD, architecture theo hệ thống đã code (v2.0 DRAFT)

### Changed

- [BRD](BRD.md), [PRD](PRD.md), [architecture](architecture.md): viết lại thành v2.0. Bản cũ mô tả một "Popper target architecture" chưa từng được hiện thực (Understand ⇄ Ground ⇄ Discover ⇄ Verify ⇄ Communicate, Analysis Ledger, manuscript); bản mới bám hệ thống đang chạy.
- Phạm vi mới: Platform (auth không mật khẩu, project và 3 project role, dataset, data connection, run, stage, gate, accept/send-back, self-healing, token budget, BYOK, admin, webhook, audit); engine dataset, hypothesis, experiment_design; AI PI (charter, stage outcome, failure, close; Critic tắt mặc định; obligation); frontend (route, workspace, Run studio).
- Giữ tên file để không làm hỏng liên kết; version ghi trong header.

Kiểm tra: đối chiếu với README, contract, router, setting và route frontend của hệ thống; `git diff --check` sạch; liên kết giữa các tài liệu trỏ tới file có thật; không có diagram phải regenerate.

## [2026-10-06] — Event stream của research run và handoff topic → hypothesis (DRAFT)

Các tài liệu handoff dưới đây đã bị xoá ở entry 2026-10-23.

### Added

- Contract event stream cho research run (BE ↔ FE): endpoint SSE (resume bằng `Last-Event-ID`), lệnh trả lời gate, pause/resume, envelope event, danh mục event theo 7 stage, điểm dừng theo 4 review mode, ánh xạ với run/review/artifact hiện có. Lý do: FE đã dựng workspace từ event (dùng mock) nên BE và engine cần spec chung.
- Handoff cho team engine: ranh giới trách nhiệm với Platform BE; API engine cung cấp (tạo run idempotent, đọc trạng thái và event, trả lời gate, pause, resume, cancel); đẩy event về BE với số thứ tự và chính sách retry; danh mục event theo stage; gate; quy tắc chia nhỏ event; 10 tình huống lỗi; cách test.
- Handoff cho Platform BE: tạo run bằng `topic`, `domains`; đọc lại event; SSE; trả lời gate; pause, resume; endpoint nhận event từ engine; happy case, 15 unhappy case, migration, checklist.

### Changed

- Stage 1–8 thay cho Understand và Hypothesize: 5 stage `scope`, `search`, `screen`, `read`, `synthesize`; `hypothesize` sinh hypothesis qua tranh luận 3 góc nhìn, mỗi hypothesis có tiêu chí bác bỏ, kèm kiểm tra tính mới và khả thi. Khoá test plan chuyển sang step đầu của `experiment`. Gate `framing` đổi thành `scope`; thêm gate `screen` cho Copilot và Full.
- Run bắt đầu từ topic và domains do người dùng nhập, không còn dùng Research context; sub-question do hệ thống sinh ở stage 2. Tạm thời run chỉ đi từ topic tới hypothesis: ẩn chọn dataset, Check the data và review mode (mặc định Copilot); phần Experiment, Report, Paper vẫn giữ trong contract, bật lại bằng cờ.
- Tên artifact trong stage plan là tên cho người dùng đọc thay vì đường dẫn file; thêm trường `reads` tuỳ chọn. Màn hình run không còn lộ tên file hay tên cột dữ liệu; bỏ hiển thị skill trên UI.
- Bổ sung stage 1 (duyệt goal), stage 4 (bản ghi literature kèm nguồn, trích dẫn, DOI; thời điểm thu thập), stage 7 (overview và cơ hội nghiên cứu xếp ưu tiên).
- SSE tách khỏi endpoint đọc event JSON phân trang; dataset của `run.started` thành tuỳ chọn vì run từ topic không có dataset.
- FE nối sẵn API cho luồng này: chọn nguồn run bằng biến cấu hình (`mock` mặc định hoặc `api`), mở lại run sau reload, Experiment/Interpret/Report/Write hiện ở dạng khoá. Mock giữ lại cho tới khi BE qua checklist.
- BRD/PRD/ERD không sửa: contract nháp chưa đổi requirement.

Kiểm tra: typecheck, lint và test của frontend đạt (184 test pass, gồm test SSE mới); chạy trọn luồng bằng Playwright ở chế độ mock và api (happy case, pause/resume, reload giữa chừng, gate sau reload, run fail, mở lại run đã xong), desktop và điện thoại, không lỗi console.

## [2026-10-02] — Conceptual ERD chỉ vẽ cho Platform BE; bỏ Organization

### Changed

- Thay Conceptual ERD chung bằng ERD riêng cho Platform BE (13 entity, 19 relationship; các file lịch sử đã xoá, xem ERD hiện tại (`diagrams/erd/AI-Research-Experimentation-Platform-ERD.drawio`)). Lý do: Popper v2 thay kiến trúc cũ nên entity core của Popper v1 không còn khớp; sơ đồ chỉ gồm những gì Platform BE quản lý.
- Entity: `User`, `Role`, `Project`, `ProjectMember`, `Dataset`, `DatasetVersion`, `ResearchContext`, `Run`, `FrameReview`, `RunArtifact`, `Comment`, `Notification`, `AuditLog`. Mỗi khái niệm xuất hiện một lần, mọi relationship có tên và cardinality crow's-foot, không có thuộc tính hay khoá. `DatasetSnapshot` đổi tên thành `DatasetVersion` theo PRD.
- Bỏ `BillingAccount`, `PublicationRelease`, `PolicyVersion`, `DecisionRequest`, `EvaluationDecision`, `DatasetAssessment`, `UsageRecord` và entity core của Popper v1.
- Trước đó cùng ngày: bỏ `Organization` (42 entity, 69 relationship) vì BRD/PRD không định nghĩa organization hay workspace; project là ranh giới cách ly dữ liệu. Thêm `User owns Project` và `Project billed through BillingAccount`.
- Quyết định nghiệp vụ đi kèm: Reviewer chỉ đọc và bình luận, không có bước ký duyệt; dataset đợt này chỉ nhận CSV.
- BRD/PRD chưa sửa: vẫn tham chiếu kiến trúc Popper cũ, cần đồng bộ riêng.

Kiểm tra: builder báo 13 entity, 19 relationship, 0 crossing; export PNG bằng draw.io và kiểm tra bằng mắt, không có đường đè entity, marker chồng hay nhãn che nhau.

## [2026-10-01] — Điều chỉnh BRD/PRD theo kiến trúc Popper cập nhật

### Changed

- [BRD v1.10](BRD.md) và [PRD v1.9](PRD.md): giữ tên file, cấu trúc module, thứ tự và mọi mã requirement; không thêm module/BR/FR.
- Theo kiến trúc: problem-first brief, Understand ⇄ Ground ⇄ Discover ⇄ Verify ⇄ Communicate, coordinator với bounded playbook; worker/decision layer là tùy chọn.
- Sửa câu mâu thuẫn: agent được viết/chạy/debug code trong sandbox; Verify tùy chọn; reserve unread units không cần approval, pin/freeze cần recorded approval; primary look đã bắt đầu không được rerun để thay outcome.
- BR-79 / Module AI: passive durable exposure/recording, round-scoped contract, Lineage/Program Error Plan kế thừa qua run, không cấp α mới cho mỗi batch/run. BR-60/80/81/87 và Module AF/AJ: tiếp tục nghiên cứu trên non-reserved data sau Verify, giữ origin/history, feedback/steering, recovery.
- Đồng bộ summary, rules, acceptance criteria, provenance, risk, demo; run không Verify vẫn có exploratory figures, interpretation, code, sources, history.
- [architecture.md](architecture.md) giữ như bản tham chiếu cũ. Diagram cần đồng bộ ở đợt riêng trước commit/PR theo [AGENTS.md](AGENTS.md).

Kiểm tra: 150 mã requirement trong BRD và 197 trong PRD giữ nguyên danh sách và thứ tự; link, code fence, cross-reference ID đạt; `git diff HEAD --check` đạt. Không chạy generator vì không sửa diagram.

## [2026-09-30] — Thêm Conceptual ERD

### Added

- Conceptual ERD dạng `.drawio` editable (đã xoá): 43 entity, 70 relationship, crow's foot, connector vuông góc; hai khung Platform và Popper (nét đứt), đường cắt qua ranh giới là interface Platform ↔ Popper; record của Popper mà Platform dùng được tô riêng.
- Model JSON và builder (đã xoá); model ghi reference nguồn cho từng entity; builder có `--check` cho geometry connector và hỗ trợ khung nhóm.
- `.gitignore`: bỏ qua output build, file tạm Office, `.DS_Store`, `__pycache__/`; thêm cấu hình Live Server cho editor.
- Mức conceptual bỏ artifact envelope, events, traces và entity phụ (Construct, DataLead, Critique, Theory, Campaign, MethodLesson, Statement); các phần này thuộc logical ERD.
- File `.drawio` đã chỉnh tay sau khi build nên chạy lại builder sẽ ghi đè chỉnh sửa.
- BRD/PRD/Use Case Spec không cần sửa: ERD chỉ mô hình hoá dữ liệu đã có.

Kiểm tra: `--check` đạt, 0 lỗi, 24 điểm cắt đều có jump arc; render bằng draw.io viewer trên Chrome headless đạt; `git diff --check` đạt. Xem [architecture.md](architecture.md).

## [2026-09-28] — Đồng bộ BRD v1.9 / PRD v1.8 với kiến trúc đích Popper

### Added

- BRD: BR-82 Research Knowledge Layer, BR-83 Research Artifacts & Visibility (Must), BR-84 Publication Views & Integrity Audit (Must), BR-85 Simulation Lab, BR-86 Theory & Observable Implications, BR-87 Research Campaign; BRule-39 (policy settings có version, không được làm yếu bảo đảm), GA-17/18, R-33→36, acceptance criteria 59–63; BR-81 Research Program branches (Should).
- PRD: Module AK (Artifacts & Publication Views), AL (Knowledge Layer), AM (Simulation Lab); FR-STATE-06, FR-REFLOOP-06, FR-LOOP-09, FR-VALID-05/06, FR-PROV-04, FR-REPRO-04/05, FR-EVAL-06, FR-RQ-04; mở rộng NFR-02/03, acceptance criteria 61–66, entities, release plan, traceability.
- [PRD §53.1 Proposed Defaults](PRD.md): giá trị đề xuất cho open decision 5–7 và 14–24 (α = 0.05; deciding interval Bonferroni 1 − α/L, Holm chỉ để báo cáo, FDR chỉ cho exploration; margin theo summary measure; bảng cỡ mẫu; δ_F/δ_N cho pack `general` và software engineering; split 50/50; look budget 5; mode và threshold của decision point ở A1; margin evaluation; capability MVP). BRD KPI-28 trỏ tới α đề xuất. Đang chờ nhóm và supervisor duyệt.

### Changed

- [BRD v1.9](BRD.md) và [PRD v1.8](PRD.md) theo bảng mapping §7.10 của [architecture.md](architecture.md); giữ tên file.
- Research loop: agent loop trong giới hạn budget và invariant, giữ state machine cũ làm workflow floor (BR-80, Module AJ). Thêm exploration/confirmation split, Analysis Ledger, look budget, Research Protocol, confirmation batch (BR-79, Module AI).
- Evidence Sufficiency Gate deterministic: Finding / Negative Result / Inconclusive tính trên adjusted interval so với δ_F / δ_N (BR-59, Module AE). `NEED_MORE_EVIDENCE`, `TRY_ALTERNATIVE_METHOD`, `REPLICATE` thành next move (BR-60, Module AF); `NEED_HUMAN_REVIEW` thành escalation. Deterministic trigger là mức sàn; confidence của decision layer chỉ được thêm escalation (BR-61, BRule-28).
- BR-78: candidate ngang điểm vào cùng một confirmation batch trong look budget, không mở nhánh song song; bỏ `co_selected_with` và cap nhánh song song, thêm quan hệ `registered_in`; chuyển từ section 11 về section 10 (lỗi đặt sai có từ v1.7).
- Experiment chỉ chạy qua registered capabilities, bỏ `run_python`/`run_sql` (BR-22/23, Module L). BR-21 thành triangulation / bounded robustness. BR-65 thành Prior-Work Assessment giới hạn theo coverage, không có nhãn `novel`. BR-48 dùng origin do hệ thống gán.
- Mở rộng BR-27 (claim type / evidential status), BR-34 (reverse provenance), BR-40 (limitation theo validity type), BR-49 (dataset-scope looks), BR-55 (replay vs re-derivation, tombstone), BR-56 (các loại state), BR-58 (screens, admission gate, circuit breaker), BR-63 (champion/challenger), BR-80 (role profiles, context), BRule-07 (causal endorsement), NFR-02/07.
- Sửa mâu thuẫn còn lại: BR-07 / FR-PROFILE-04 (quan hệ hai biến chỉ trên exploration partition); BR-12 / FR-CLEAN-04 (cleaning sau split là protocol deviation); BR-41 / Module W (Negative Result và Inconclusive hiển thị ngang Finding); BR-42 (thêm confirmation batch, severity checks, claim level); BR-59 / Module AE (two-sided và directional); BRule-27 / PP-11 (bỏ "re-plan" khỏi technical retry); FR-EVAL-04 khớp BR-46; FR-VIZ-02 (chỉ registered chart capability); BR-25 (tách stability check khỏi replication); BR-16 / FR-RQ-01/02 (trường Research Brief, gap, intake trước khi đọc dữ liệu); BR-44/45 / FR-EVAL-02 (null / planted-signal ground truth, false-finding rate, power); FR-ADMIN-04 (settings có policy version).
- Tính lại phần định lượng §53.1: Holm thành simultaneous interval Bonferroni cho quyết định sufficiency (BR-49, FR-MTEST-02 làm rõ theo); số run evaluation từ 200 thành khoảng 655 mỗi arm cho margin 0.03 (khoảng 1.470 cho margin 0.02); thêm margin theo từng measure (d, r, β, OR, Cramér's V, η²) và bảng cỡ mẫu.
- [architecture.md](architecture.md): sửa link BRD/PRD hỏng thành link tới file DRAFT; phần "Proposed BRD/PRD changes" thành đã áp dụng, chờ supervisor sign-off.
- Diagram chưa đồng bộ: Activity/Sequence/Use Case/Context còn mô tả outcome cũ và luồng tuyến tính; cần cập nhật và regenerate ở đợt riêng theo [AGENTS.md](AGENTS.md).

Kiểm tra: kiểm tự động đạt (BR/BRule đúng thứ tự và section, MoSCoW và traceability đầy đủ, không tham chiếu ID không tồn tại, không FR trùng, acceptance criteria PRD liên tục 1–66, code fence cân bằng); `git diff --check` sạch. Còn tồn đọng có sẵn từ trước: architecture.md tham chiếu hai file chưa có trong repository. Chưa chạy diagram generator.

## [2026-09-24] — Chuẩn hóa tài liệu REQ-TOOL và cập nhật package diagram

### Added

- Bản chuẩn hóa [BRD](BRD.md) v1.8 và [PRD](PRD.md) v1.7 theo định dạng REQ-TOOL (đã xoá); giữ hai file DRAFT nguồn.

### Changed

- Cập nhật Use Case diagram, Activity và Sequence artifacts/builders theo các entry đồng bộ BRD/PRD.
- Backup Context draw.io là artifact kỹ thuật, không phải nguồn nội dung; Context model và builder là nguồn cho Context DFD Level 0.

Kiểm tra: `git diff --check` đạt; kết quả validation diagram nằm ở entry tương ứng. Diagram: Context (`diagrams/context-diagrams/AI-Research-Experimentation-Platform-Context.drawio`), Activity (`diagrams/activity-diagrams/AI-Research-Experimentation-Platform-Activity-Main-Flows.drawio`), Sequence (`diagrams/sequence-diagrams/AI-Research-Experimentation-Platform-Main-Flows-Sequence.drawio`), Use Case (`diagrams/usecase-diagrams/AI-Research-Experimentation-Platform-Use-Case.drawio`).

## [2026-09-23] — System Context theo DFD Level 0

### Added

- Context — DFD Level 0 (`diagrams/context-diagrams/AI-Research-Experimentation-Platform-Context.drawio`) dạng `.drawio` editable, kèm context model (`diagrams/context-diagrams/context_diagram.json`) và context builder (`diagrams/context-diagrams/build_context_diagram.py`): sáu external entity, một process trung tâm, 25 labeled data flow cấp cao theo BRD/PRD.
- Layout theo reference: Researcher ở trên, Project Manager/System Administrator bên trái, provider bên phải, Reviewer bên dưới; nới corridor để connector không chồng; nhãn flow sát làn mũi tên, rút gọn nhãn dài, tăng cỡ chữ.
- Loại module nội bộ và Secure Sandbox khỏi external boundary; AI/LLM Provider và Structured Decision Provider ở mức abstraction, không khóa vào vendor.

Kiểm tra: builder đạt (layout DFD Level 0 deterministic, không cần Graphviz); validator `--strict --score` 0 error, 0 warning, score 0; render draw.io 31.4.5 và kiểm tra trực quan; `git diff --check` đạt. Use Case, Activity, Sequence không đổi.

## [2026-09-22] — 30 Sequence UC, Activity theo BRD v1.8 / PRD v1.7

### Changed

- Activity — Main Flows (`diagrams/activity-diagrams/AI-Research-Experimentation-Platform-Activity-Main-Flows.drawio`) và builder (`diagrams/activity-diagrams/update_activity_diagram.py`): đồng bộ với BR-64/65/73-75/78 (Structured Idea Record/Reflection, optional novelty assessment, bounded tied candidates, immutable branch snapshots, sibling join, shared testing family, provenance/evaluation metadata, trang Final Outputs & Manuscript). Sửa thứ tự Hypothesis Selection Gate, đưa novelty về đúng lane, chuyển method-cap sang Experiment Planner / AI Agent, giới hạn reviewer override ở Researcher, cập nhật ownership của Evaluation, thêm nhánh Approved / Rejected–Revise–Automated Review cho Final Outputs.
- Sequence — Main Flows (`diagrams/sequence-diagrams/AI-Research-Experimentation-Platform-Main-Flows-Sequence.drawio`) và builder (`diagrams/sequence-diagrams/build_sequence_diagrams.py`): từ 24 lên 30 trang UC (UC-25–UC-30: Research Definition, Hypotheses, Experiments, Research Findings, Research Outputs, System Administration); đồng bộ UC-10–UC-16, UC-18–UC-24. UC-10: novelty có `opt [Novelty feature enabled]` và nhánh `SOURCE / NOT ASSESSED`; UC-11: human review optional, cho phép high-confidence auto-continue.
- Use Case diagram giữ nguyên; BRD/PRD không sửa vì là source input.

Kiểm tra: biên dịch hai builder đạt; Sequence sinh đúng 30 trang UC-01..UC-30; activitylint `--strict` và validator `--strict --score` của Activity, Sequence đạt (0 error, 0 warning, score 0); semantic QA đạt (0 lỗi message actor, return source, fragment parent); render draw.io 31.4.5 đạt trên các trang đã chọn; `git diff --check` đạt.

## [2026-09-22] — Refresh editable diagram package

### Added

- Backup kỹ thuật của diagram nằm trong phạm vi staged.

### Changed

- Cập nhật diagram editable Activity, Sequence, Use Case cùng builder source-backed tương ứng. BRD, PRD, Use Case Spec không đổi vì không đổi requirement.

### Removed

- Hai sequence artifact đã superseded.

Kiểm tra: activitylint `--strict` đạt; Activity validator 0 error, 1 cảnh báo crossing, score 10; Main Sequence đạt, score 0; Use Case 0 error, 56 cảnh báo geometry của system boundary/nested layout, score 355, giữ nguyên theo phạm vi yêu cầu; `git diff --cached --check` đạt.

## [2026-09-22] — Local tooling cleanup

### Removed

- Metadata và worktree local của các công cụ agent không còn dùng; rule/reference tương ứng trong [AGENTS.md](AGENTS.md) và registry này.

Kiểm tra: không có tài liệu canonical hay diagram editable nào bị xoá; local link và cross-reference kiểm tra lại.

## [2026-09-22] — Documentation governance

### Added

- [AGENTS.md](AGENTS.md) với documentation-first gate: cập nhật tài liệu và changelog trước khi commit hoặc PR.
- Registry tập trung liên kết toàn bộ tài liệu, flow reference, diagram editable và source builder. Task này không regenerate hay sửa nội dung diagram.

Kiểm tra: local link trong changelog và AGENTS.md đạt; `git diff --check` sạch.

### Gói tài liệu ban đầu

- Tài liệu nguồn: [BRD v1.8 Draft](BRD.md), [PRD v1.7 Draft](PRD.md). Use Case Specification không có file canonical; Use Case diagram giữ nguyên theo scope.
- Diagram: Context (`diagrams/context-diagrams/AI-Research-Experimentation-Platform-Context.drawio`), Activity (`diagrams/activity-diagrams/AI-Research-Experimentation-Platform-Activity-Main-Flows.drawio`), Use Case (`diagrams/usecase-diagrams/AI-Research-Experimentation-Platform-Use-Case.drawio`), Sequence (`diagrams/sequence-diagrams/AI-Research-Experimentation-Platform-Main-Flows-Sequence.drawio`).
- Builder: Context model (`diagrams/context-diagrams/context_diagram.json`), Context builder (`diagrams/context-diagrams/build_context_diagram.py`), Use Case builder (`diagrams/usecase-diagrams/build_usecase_diagram.py`), Sequence builder (`diagrams/sequence-diagrams/build_sequence_diagrams.py`), [README](README.md), [AGENTS.md](AGENTS.md).
- Backup kỹ thuật của Use Case diagram (đã xoá) không phải source of truth.

### Quy ước registry

- BRD, PRD và Use Case Spec là nguồn nội dung nghiệp vụ/chức năng.
- File `.drawio`/`.xml` là artifact editable, giữ nguyên khả năng chỉnh sửa; PNG là flow reference trực quan.
- Builder là source-backed generator: khi flow hoặc quan hệ thay đổi, cập nhật builder và regenerate artifact.
- Metadata nội bộ của Git và file tạm của môi trường không thuộc documentation package canonical.
