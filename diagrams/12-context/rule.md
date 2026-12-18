# Rule: Context Diagram — BeyondAI-Scientist Workspaces

## Phạm vi và nguồn

Một page context **target-state** cho toàn product FE–Platform API–Scientific
Core/LOGOS. System trung tâm tên **BeyondAI-Scientist**. Bốn Workspace là Data,
Question & Hypothesis, Experiment Design và Execution; mỗi Run là một phiên
làm việc, handoff giữa Workspace qua Link đã duyệt và ghim phiên bản/hash.

- Semantics: brief Workspace và UC map “New heading” ngày 2026-12-12;
  Execution theo `logos-final.txt`, D9–D11 và “4 · Thực thi”.
- Code đối chiếu: `logos/services/management/src/management/workspace/`,
  `packages/agent/src/logos_agent/config.py` và
  `packages/question/src/logos_question/literature/search.py`.
- Chi tiết nguồn và mismatch: [`README.md`](README.md).
- Layout baseline: page `main-2` hiện có; dữ liệu builder tại
  [`functional_scope.json`](functional_scope.json). Không lấy semantics từ
  inventory `modules` lịch sử trong JSON.

## Style và nội dung

- Giữ grammar cũ: một ellipse trung tâm, participant/external là rectangle,
  tên đậm, Arial, nền trắng, line đen và route vuông góc. Giữ tọa độ, kích
  thước, port và route của các cell có sẵn; chỉ đổi nội dung.
- Ellipse chỉ ghi tên product; FE, backend và Scientific Core nằm bên trong
  boundary, không thành các node riêng. Không có title hay note trên canvas.
- Giữ năm role: Platform Operator, Tenant Admin, Project Manager, Researcher
  và Reviewer. Project Manager quyết Link và khóa Protocol; Researcher trả lời
  agent, duyệt thay đổi, quản lý Run và Link; Reviewer phản biện thiết kế.
- External gồm **Model Provider**, **Literature Sources** (OpenAlex, Crossref, arXiv,
  Semantic Scholar), **External Data Sources**, **Sandbox**. Không vẽ trực tiếp
  model provider sau Model Provider. Semantic Scholar phụ thuộc key, không bảo đảm
  nguồn luôn khả dụng.
- Có **68 luồng, 10 node**: 64 lane cũ với vocabulary Workspace/Run/Link mới,
  cộng bốn lane Sandbox ở vị trí Local Node cũ của builder. Không phục hồi
  benchmark. Slot layout rỗng chỉ tồn tại trong phép tính, không hiển thị.
- Không dùng Research Run như pipeline tự động hoặc AI PI orchestration.
  Các output chính là data handoff, Research Canvas, question handoff,
  Protocol, Run/Result, Study Record và Link; Skills ghim theo Workspace.
- Execution thể hiện target: manifest, predictions, metrics, logs, Result
  có claim label, independent recompute, reproducibility và holdout exposure.
  Không diễn giải nội dung đó thành trạng thái code đã hoàn thiện.
- Link accept/decline do requester thực hiện theo code; quy tắc này thay thế
  quy tắc Link trong brief.
- Connector label dùng tiếng Anh, mô tả request, decision, input hoặc result.
  Một chiều cho mỗi edge; trao đổi hai chiều có hai cạnh với nhãn riêng.
- Endpoint attach đúng participant/ellipse, không dangling, không xuyên node
  khác hoặc chồng route. Tenant Admin giữ lane riêng phía trên trái.
- Một file, một page `main-2`; không đổi tên file. Không export PNG trong task
  này; controller export Draw.io và kiểm render sau cùng.

## Validation

- `python3 -m py_compile diagrams/12-context/build_context_diagram.py`.
- `python3 diagrams/12-context/build_context_diagram.py` chạy không lỗi.
- `xmllint --noout diagrams/12-context/System-Context-Diagram.drawio`.
- Extractor: một page, 10 node, 68 edge, không dangling edge; không nhãn mã FE
  hoặc module trên canvas. Flow count chỉ tính edge thực sự được render.
- So sánh geometry/style/endpoint của các cell có sẵn với source trước sửa;
  kiểm route vuông góc, giao cắt, chồng cạnh và xuyên node.
- `git diff --check -- diagrams/12-context`; kiểm render do controller thực
  hiện sau export. Không báo đã kiểm render nếu chỉ kiểm XML/geometry.
