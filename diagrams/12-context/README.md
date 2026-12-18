# Context Diagram — BeyondAI-Scientist Workspaces

Context view **target-state** cho toàn product FE–Platform API–Scientific
Core/LOGOS. Nội dung theo brief Workspace và UC map ngày 2026-12-12; giữ style,
geometry và routing của page `main-2` hiện có. Không đổi tên file hoặc page.

## Artifact

- Builder: [`build_context_diagram.py`](build_context_diagram.py).
- Dữ liệu label/flow: [`functional_scope.json`](functional_scope.json).
- Editable source: [`System-Context-Diagram.drawio`](System-Context-Diagram.drawio),
  một page `main-2`, **10 node, 68 luồng**.
- Quy tắc: [`rule.md`](rule.md).
- PNG hiện có chưa được export lại trong đợt này; controller export bằng Draw.io.

## Phạm vi và trao đổi

Ellipse **BeyondAI-Scientist** là một process context duy nhất, bao gồm frontend,
Platform API/backend và Scientific Core/LOGOS. Bốn Workspace trong phạm vi là
Data, Question & Hypothesis, Experiment Design và Execution. Project chứa
Workspace; mỗi Workspace giữ dữ liệu và Study Record qua nhiều Run. Run là một
phiên làm việc có đầu vào ghim phiên bản, đầu ra và metric, không phải pipeline
tự động xuyên các Workspace.

| Participant / external system | Trao đổi chính |
|---|---|
| Platform Operator | User, model and connection administration; health, audit and Workspace Run metrics |
| Tenant Admin | Tenant settings, default resource limits, usage and cost reports |
| Project Manager | Project, member and budget settings; Link decisions; Protocol locks; Release approvals |
| Researcher | Workspace creation; Run start/finish/stop; agent answers and change approvals; Skill pinning; Link requests, withdrawal and responses; release sharing |
| Reviewer | Design step review requests, findings, revisions and comparison artifacts |
| Model Provider | Workspace agent and Design Assistant inference; independent Critic and reviewer requests and responses |
| Literature Sources: OpenAlex, Crossref, arXiv, Semantic Scholar | Literature search, paper lookup, citation links, abstracts and bibliographic metadata |
| External Data Sources | Authorized source browsing, dataset previews and imports |
| Sandbox | Code execution and design dry runs; versioned inputs and sealed-data restrictions; kernel lifecycle; outputs, logs and status |

Link mang sản phẩm đã công bố theo phiên bản và hash: người gửi đề nghị, Project
Manager approve/request changes/reject, người gửi có thể revise/withdraw, rồi
accept/decline sau phê duyệt. Accept ghim phiên bản đã duyệt vào Workspace đích
và bắt đầu Run tiếp theo; decline không chạy gì. Thiết kế đi qua review, dry run và Project
Manager khóa Protocol. Các output của Data, Question và Design thay nhãn stage,
AI PI, journal/manuscript và benchmark của mô hình cũ.

## Nguồn và giới hạn xác minh

Code được đối chiếu read-only tại
`/Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos`:

- `services/management/src/management/workspace/runs.py`, `runs_routes.py`,
  `links.py`, `links_routes.py`, `router.py`: Runs, Links, approvals và Skills.
- `services/management/src/management/workspace/question/agent.py`:
  `SearchSettings`, `question_search_literature` và paper/citation tools.
  `packages/question/src/logos_question/literature/search.py` dựng bốn provider
  OpenAlex, Crossref, arXiv và Semantic Scholar. Semantic Scholar được bỏ qua và
  ghi lý do nếu không có key; diagram không khẳng định mọi nguồn luôn khả dụng.
- `packages/agent/src/logos_agent/config.py`: OpenAI Agents SDK qua Model Provider.
- `services/management/src/management/workspace/data/sandbox.py`: Docker sandbox,
  chặn mạng, kiểm quyền đọc outcome, lưu output và log; `workspace/design/routes.py`
  xác nhận dry run trong sandbox.
- `docs/frontend-handoff.md`, `workspace-architecture-review.md`,
  `workspace-handoff-contract.md`, `hypothesis-workspace-method.md`: đối chiếu
  mô hình Workspace, artifact và handoff.

Execution là hành vi đích từ `logos-final.txt`, mục D9–D11 và “4 · Thực thi”:
Protocol đã khóa, Run manifest, prediction, metric, log, Result với độ bất định
và claim label, tính lại metric độc lập, kiểm tái lập, mở holdout một lần sau
lock. Không coi các nhãn Execution là bằng chứng runtime đã hoàn thiện.

`links_routes.py:respond_link` và `links.respond` xác nhận accept/decline thuộc
**requester**; quy tắc này thay thế quy tắc Link trong brief. Năm role giữ
vocabulary theo brief; tên Tenant
Admin không khẳng định migration phân quyền đã hoàn tất.

## Delta và bảo toàn layout

- Từ 64 lên **68 luồng**: giữ 64 lane hiện có và thêm bốn trao đổi Sandbox vào
  vị trí Local Node trống đã có trong builder. Không khôi phục benchmark.
- Box AI Model Providers đổi thành **Model Provider**; box Literature Sources ghi đủ
  bốn provider đã kiểm trong Question Workspace. System giữ tên sản phẩm
  **BeyondAI-Scientist**.
- Ellipse giữ `(1290, 640, 960, 720)`; các box có sẵn giữ nguyên tọa độ, kích
  thước, style, port và route. Sandbox dùng box `(500, 1680, 340, 170)` của
  builder, cùng grammar rectangle. Font Arial, nền trắng, line đen vuông góc.
- ID nguồn cũ chỉ giữ để bảo toàn lane. `modules` trong JSON là inventory lịch
  sử; label hiện hành lấy từ `compact_flows`/`extra_flows`. Slot benchmark đã
  bỏ được giữ rỗng trong phép tính geometry, không sinh node/edge/label.
- Không có note hoặc title chung trên canvas; không bung node nội bộ.

## Sinh lại và validation

```bash
python3 -m py_compile diagrams/12-context/build_context_diagram.py
python3 diagrams/12-context/build_context_diagram.py
xmllint --noout diagrams/12-context/System-Context-Diagram.drawio
git diff --check -- diagrams/12-context
```

Sau khi sinh, kiểm extractor: một page `main-2`, 10 node, 68 edge, không dangling
edge. So sánh geometry/style/endpoint với source trước sửa cho các cell có sẵn;
kiểm route vuông góc, giao cắt và xuyên node. XML/geometry không thay thế kiểm
render trực quan. Không export PNG trong task này; controller thực hiện export
và kiểm render sau cùng.

Kết quả kiểm ngày 2026-12-12: compile, builder và xmllint pass; extractor xác
nhận 10 node/68 edge, 0 dangling; toàn bộ 64 flow cũ giữ geometry/style/endpoint;
0 giao cắt/chồng cạnh và 0 route xuyên node ngoài endpoint. Chưa kiểm render
trực quan; PNG giữ nguyên theo brief.
