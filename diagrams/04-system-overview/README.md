# System Overview — BeyondAI-Scientist

Cập nhật nội dung ngày 2026-12-12 cho mô hình bốn Workspaces. Từ 2026-12-15, Report 7 dùng ba hình: System Architecture (Figure 15) và Workspace Architecture (Figure 16) vẽ theo tầng UML 2 với icon màu qua [uml_layers.py](uml_layers.py); Deployment (Figure 17) giữ UML phẳng trắng/đen. AI Research và Harness Core đã gộp thành Workspace Architecture; file cũ giữ lại, không còn trong report. Không đổi tên file hoặc thêm page/tab.

## File được dùng cho report

README trước đợt sửa này xác định hai hình ở Report 7 IV 1.1:

| Hình | Source editable | Builder | PNG cùng tên | Mapping được ghi trước đây |
|---|---|---|---|---|
| System Architecture | [System-Architecture-Diagram.drawio](System-Architecture-Diagram.drawio), một page `System Architecture` | [build_system_architecture.py](build_system_architecture.py) | `System-Architecture-Diagram.png` | IV-1 |
| Workspace Architecture (Figure 16) | [Workspace-Architecture.drawio](Workspace-Architecture.drawio), một page `Workspace Architecture` | [build_workspace_architecture.py](build_workspace_architecture.py) | `Workspace-Architecture.png` | Gộp AI Research và Harness Core |
| Deployment | [Deployment-Diagram-Production.drawio](Deployment-Diagram-Production.drawio), một page `Deployment-Diagram-Production` | [build_deployment_diagram.py](build_deployment_diagram.py) | `Deployment-Diagram-Production.png` | IV-2 |
| AI Research Architecture, được yêu cầu cập nhật trong brief | [AI-Research-Architecture.html](AI-Research-Architecture.html), một SVG | [build_ai_research_architecture.py](build_ai_research_architecture.py) | `AI-Research-Architecture.png` | Builder cũ ghi Figure IV-2; README cũ chưa liệt kê hình này |

Mapping AI Research và Deployment cùng ghi IV-2 trong các nguồn cũ. Chưa xác minh caption cuối của report; không tự đổi số hình. PNG hiện có chưa đồng bộ với source mới: brief giao việc export bằng draw.io cho controller, nên đợt này không export PNG.

Các file `System-Architecture-Diagram-v2.*`, `System-Architecture-v3-*` và builder tương ứng không thuộc danh sách report mà README cũ xác nhận; giữ nguyên trong phạm vi công việc này. Harness Core có phạm vi cập nhật riêng ở mục cuối. Builder AI Research chỉ import drawing helpers từ `build_system_architecture_v3.py`, không chạy generator các hình v3.

## Phạm vi và nguồn

- **System Architecture và AI Research: transition.** Ba Workspaces Data, Question & Hypothesis và Experiment Design có runtime trong code. Execution thể hiện **target-state** theo `logos-final.txt`, phần Stage 4 và D1–D18 trong brief Report 7. Không suy ra rằng production đã triển khai đủ bốn Workspaces.
- **Deployment: current-state của khai báo Compose production**, không phải kiểm tra container đang chạy trên máy chủ. Không thay các service còn được Compose khai báo thành các container Workspace tưởng tượng.
- Code đọc tại `capstone-projects/projects/logos`; không đọc file môi trường. Những liên kết dưới đây trỏ tới checkout sibling dùng để đối chiếu.

| Nội dung | Nguồn code hoặc tài liệu |
|---|---|
| Workspace kinds, capabilities và handoff đã đăng ký | [kinds.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/kinds.py), [workspace-architecture-review.md](../../../capstone-projects/projects/logos/docs/workspace-architecture-review.md) |
| Project, Workspace, Run và Link | [frontend-handoff.md](../../../capstone-projects/projects/logos/docs/frontend-handoff.md), [workspace-handoff-contract.md](../../../capstone-projects/projects/logos/docs/workspace-handoff-contract.md) |
| Agent, OpenAI Agents SDK và Model Provider | [runtime.py](../../../capstone-projects/projects/logos/packages/agent/src/logos_agent/runtime.py), [config.py](../../../capstone-projects/projects/logos/packages/agent/src/logos_agent/config.py), [turns.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/turns.py) |
| Skill Registry, pin và đề nghị nâng phiên bản | [skill_context.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/skill_context.py) |
| Study Record, version, hash và audit chain | [models.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/models.py) |
| Sandbox kernel, namespace riêng cho Workspace | [kernel.py](../../../capstone-projects/projects/logos/packages/exec/src/logos_exec/kernel.py) |
| Question, Research Canvas và sáu pha | [hypothesis-workspace-method.md](../../../capstone-projects/projects/logos/docs/hypothesis-workspace-method.md) |
| Assistant, Methodologist, Skeptic, Critic, dry run và PM lock | [workspace-architecture-review.md](../../../capstone-projects/projects/logos/docs/workspace-architecture-review.md), [design routes](../../../capstone-projects/projects/logos/services/management/src/management/workspace/design/routes.py) |
| Production backend: service, image, network và volume | [docker-compose.prod.yml](../../../capstone-projects/projects/logos/deploy/docker-compose.prod.yml) |
| Production frontend | [frontend Compose](../../../capstone-projects/projects/ai-research-platform-fe/docker/docker-compose.prod.yml) |
| Backup build | [Dockerfile](../../../capstone-projects/projects/logos/deploy/backup/Dockerfile) |
| Kernel host và sandbox có trong môi trường development | [docker-compose.dev.yml](../../../capstone-projects/projects/logos/deploy/docker-compose.dev.yml) |

Nguồn thiết kế đích là `logos-final.txt` và `logos-platform.txt` tại scratchpad Report 7 được brief trỏ tới; thứ tự UC theo cột **New heading** của `uc-map.md`. Khi khác code, brief là căn cứ cho Execution và hành vi đích; khác biệt được giữ rõ dưới đây.

## Nội dung hai hình kiến trúc

- System Architecture bỏ AI PI và hàng năm research engines, thay bằng bốn Workspaces cùng agent, Skill Registry, sandbox kernel và Study Record. Mọi edge có nhãn động từ. File storage phản ánh cấu hình R2 hoặc local volume, không còn khẳng định R2 là bắt buộc.
- AI Research thể hiện bốn Workspaces dùng chung Study Record chứa đối tượng theo phiên bản và hash, approvals cùng exposure ledger. Mỗi Workspace có agent qua OpenAI Agents SDK/Model Provider và Skills ghim phiên bản. Các vai Assistant, Methodologist, Skeptic và Critic độc lập thay cho AI PI. Code thực thi bảy luật: provenance, no peeking, full ledger, claim limits, independent checks, human decisions và reproducibility. Skills không phải lớp bảo vệ duy nhất.
- Data có chín pha 0–8 và công bố data handoff. Question & Hypothesis có sáu pha, Research Canvas và literature search. Experiment Design chứa nhiều design, đi S1–S9, review và sandbox dry run; Project Manager khóa Protocol.
- Execution đích nhận Protocol đã khóa, mở Experiment thành các Run có manifest, seed, dự đoán, metrics, logs và hash; tính lại metric độc lập, chạy lại để kiểm định danh/dự đoán, tạo Result có độ bất định và nhãn exploratory hoặc confirmatory. Holdout chỉ được mở một lần sau lock; lịch sử exposure luôn được giữ.
- Các Workspaces có thể dùng riêng. Link chuyển sản phẩm có phiên bản được duyệt; không vẽ một pipeline tự động gọi các engines. Target: requester đề nghị, PM duyệt/đề nghị sửa/từ chối, sender có thể rút, Workspace nhận accept/decline. Researcher duyệt các thay đổi cần quyết định trước khi thực hiện.

## Đối chiếu container production

| Thành phần | Kết quả và thay đổi trên hình |
|---|---|
| Backend Compose | Chín service: `db`, `migrate`, `api`, `backup`, `hypothesis`, `experiment-design`, `execution`, `writing`, `oversight`. Giữ đúng tên; loại `dataset` và `integration-worker` vì không còn khai báo. |
| Frontend Compose | Một service `fe`, image `capstone-fe`, port container 3000 và host mặc định loopback 3010. API dùng port 8080. |
| Backend artifacts | `api`/`migrate` dùng `capstone-be`; năm service còn lại dùng `capstone-<service>`. `backup` build từ `deploy/backup`, base Postgres 16 có rclone, không dùng image `capstone-be`. |
| Networks | `db`, `migrate`, `backup` trên `default`; `api` trên `default` và `capstone-net`; năm service còn lại và `fe` trên `capstone-net`. |
| Volumes | `platform_db_data`, `platform_storage`, `backup_work`, và năm volume `*_runs` đúng Compose. Backup mount `platform_storage` chỉ đọc. |
| Protocols | HTTP 8080 tới API, 8003 tới oversight, 8000 tới bốn service còn lại; TCP 5432 tới Postgres; HTTPS tới các dịch vụ ngoài. Các đường từ API có attach point và lane riêng. |
| Ingress | Compose không khai báo Traefik. Bỏ tên container Traefik; thể hiện tunnel ở host phía ngoài Docker, theo comment và loopback port bindings trong Compose. Chưa xác minh daemon, cấu hình routing hoặc địa chỉ production thực tế. |
| Storage | `STORAGE_BACKEND` là lựa chọn cấu hình rõ ràng: R2 hoặc local được cho phép. R2 được ghi là dịch vụ khi có cấu hình; local dùng volume. Không đọc giá trị môi trường để đoán production chọn nhánh nào. |
| Local Node | Giữ device bên ngoài với runner gọi API qua HTTPS; không tính runner thành service trong Compose production chính. |

## Khác biệt còn lại với thiết kế đích

1. `kinds.py` đăng ký Execution nhưng chưa có toolkit/phase/handoff tương đương ba Workspaces đầu. Design → Execution chưa có sản phẩm ra trong lifecycle Link. Không coi service `execution` cũ trong production là bằng chứng đã có Execution Workspace hoàn chỉnh.
2. [links_routes.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/links_routes.py) hiện ghi requester accept/decline Link đã duyệt. Brief yêu cầu Workspace nhận; hình thể hiện đích, không khẳng định quyền hiện tại đã khớp.
3. SDK, independent Critic, Study Record và Skill pin có bằng chứng code. Kernel có implementation và `kernel-host` trong Compose development, nhưng production Compose chưa khai báo kernel host/docker proxy hoặc cấu hình agent tương ứng. Độ phủ toàn bộ bảy luật trên Execution còn là yêu cầu đích, chưa được kiểm tra runtime end-to-end trong đợt vẽ này.
4. Năm vai hiển thị giữ theo brief: Researcher, Project Manager, Reviewer, Tenant Admin, Platform Operator. Code có các biểu diễn quyền kỹ thuật khác; không dùng tên role từ pipeline cũ để đổi tên actor trên hình.

## Sinh lại và validation

Chạy từ repository root:

```bash
python3 diagrams/04-system-overview/build_system_architecture.py
python3 diagrams/04-system-overview/build_ai_research_architecture.py
python3 diagrams/04-system-overview/build_deployment_diagram.py
xmllint --noout diagrams/04-system-overview/System-Architecture-Diagram.drawio diagrams/04-system-overview/Deployment-Diagram-Production.drawio
python3 /Users/ngothanhdat/.agents/skills/diagram-design/scripts/self_check.py diagrams/04-system-overview/AI-Research-Architecture.html
python3 /Users/ngothanhdat/.agents/skills/diagram-design/scripts/verify_geometry.py diagrams/04-system-overview/AI-Research-Architecture.html
git diff --check -- diagrams/04-system-overview
```

Kết quả: ba builder chạy thành công; hai source draw.io hợp lệ XML; SVG self-check/geometry không báo finding; kiểm tra whitespace sạch. Không export PNG, không sửa caption report, không stage/commit. Render review chưa hoàn tất: draw.io CLI không khởi động được trong sandbox, browser CLI không ghi được socket directory mặc định. Controller cần export và xem hình cuối.

## Harness Core Architecture

Cập nhật riêng ngày 2026-12-12 theo implementation của LOGOS tại nhánh `dev`, commit `e34a2687f850a6308115b206000057b1572a5e2e` (checkout sạch khi đối chiếu). Nguồn là code, không dùng thiết kế đích hoặc các stage engines cũ. Đây là đối chiếu implementation, không phải xác nhận container hay cấu hình model của máy chủ production đang chạy.

- Editable: [Harness-Core-Architecture.drawio](Harness-Core-Architecture.drawio), một page `Harness Core`.
- Builder: [build_harness_core.py](build_harness_core.py).
- Render: [Harness-Core-Architecture.png](Harness-Core-Architecture.png).
- Giữ nguyên helper [layer_diagram.py](layer_diagram.py), sáu tầng, palette, Arial, kích thước, icon và hình học; chỉ đổi nhãn và nội dung. Năm mũi tên thể hiện chuỗi trách nhiệm từ mở turn tới ghi record, không phải pipeline giữa các Workspace hoặc sơ đồ deployment.

| Tầng | Khối trên hình | Code module làm căn cứ |
|---|---|---|
| 1 Workspaces | Project Workspaces | [workspace/models.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/models.py) (`Workspace.project_id`), [workspace/kinds.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/kinds.py) (registry của các kind) |
| 1 Workspaces | Workspace Run | [workspace/runs.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/runs.py) (`Run`, `open_run`, `finish_run`, inputs, outputs và metrics) |
| 2 Agent setup | Workspace agent | [workspace/turns.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/turns.py) (`make_runtime`, `build_runtime`, `read_input_tool`), [workspace/skill_context.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/skill_context.py) (`skill_source`) |
| 3 Runtime | OpenAI Agents SDK | [logos_agent/runtime.py](../../../capstone-projects/projects/logos/packages/agent/src/logos_agent/runtime.py) (`Agent`, `SandboxAgent`, `Runner.run_streamed`) |
| 3 Runtime | Model Provider | [logos_agent/config.py](../../../capstone-projects/projects/logos/packages/agent/src/logos_agent/config.py) (`AgentConfig`, `build_model`, OpenAI-compatible Chat Completions hoặc Responses), [workspace/turns.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/turns.py) (`model_for`) |
| 3 Runtime | Agent sessions | [workspace/models.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/models.py) (`AgentSession.run_state`), [logos_agent/runtime.py](../../../capstone-projects/projects/logos/packages/agent/src/logos_agent/runtime.py) (`_close`, `resume_stream`, SDK `RunState`) |
| 4 Control | Tool guards | [logos_agent/runtime.py](../../../capstone-projects/projects/logos/packages/agent/src/logos_agent/runtime.py) (`_guarded`, `_evidenced`, `_call`, phase refusal và disclosure), [logos_agent/sandbox.py](../../../capstone-projects/projects/logos/packages/agent/src/logos_agent/sandbox.py) (`shell_guardrail`) |
| 4 Control | Tool approvals | [logos_agent/runtime.py](../../../capstone-projects/projects/logos/packages/agent/src/logos_agent/runtime.py) (`needs_approval`, interruptions, `waiting_approval`), [workspace/router.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/router.py) (`decide_approvals`) |
| 4 Control | Questions | [logos_agent/questions.py](../../../capstone-projects/projects/logos/packages/agent/src/logos_agent/questions.py) (question contract và `waits`), [workspace/ask.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/ask.py) (choose, answer, clarify, defer) |
| 5 Tools | Workspace tools | [workspace/data/tools.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/data/tools.py) (`data_toolkit`), [workspace/question/agent.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/question/agent.py) (`question_toolkit`), [workspace/design/toolkit.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/design/toolkit.py) (`design_toolkit`) |
| 5 Tools | Skill tools | [logos_agent/skills.py](../../../capstone-projects/projects/logos/packages/agent/src/logos_agent/skills.py) (`list_skills`, `read_skill`), [workspace/skill_context.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/skill_context.py) (`WorkspaceSkills.read`), [skills/models.py](../../../capstone-projects/projects/logos/services/management/src/management/skills/models.py) (Skill Registry và version pins) |
| 5 Tools | Sandbox execution | [workspace/data/sandbox.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/data/sandbox.py) (`DataSandbox`, `DockerSandboxClient`, network off), [logos_agent/sandbox.py](../../../capstone-projects/projects/logos/packages/agent/src/logos_agent/sandbox.py) (SDK Shell), [workspace/data/code.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/data/code.py) (cleaning code), [workspace/design/run.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/design/run.py) (design dry run) |
| 6 State | Study Record | [workspace/models.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/models.py) (`StudyRecord`, append-only trigger), [workspace/record.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/record.py) (`append_record`, hash và audit) |
| 6 State | Versioned objects | [workspace/objects.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/objects.py) (version, lifecycle, provenance và stale propagation), [workspace/models.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/models.py) (`WorkspaceInput`) |

Các toolkit gọi thư viện nghiệp vụ, không gọi stage engines: [workspace/data/store.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/data/store.py) dùng port/objects của [logos_data/record.py](../../../capstone-projects/projects/logos/packages/data/src/logos_data/record.py); [logos_question/proposals.py](../../../capstone-projects/projects/logos/packages/question/src/logos_question/proposals.py) kiểm tra và lưu Question/Hypothesis; [logos_design/check.py](../../../capstone-projects/projects/logos/packages/design/src/logos_design/check.py) kiểm tra dry run. Các library được gom vào khối Workspace tools để giữ hình ngắn.

Giới hạn implementation cần đọc cùng hình:

1. Registry có năm kind: Data, Question & Hypothesis, Experiment Design (`design`), Execution và Explore. Code có Explore, nhưng hình không vẽ vì Report 7 đã bỏ Explore khỏi phạm vi. Execution và Explore chưa có toolkit riêng trong `kinds.registry()`; runtime vẫn tạo agent dùng công cụ đọc chung và Skills nếu có. Không gán toolkit, phase hay handoff hoàn chỉnh cho Execution.
2. Approval phụ thuộc nhãn tool, mode và evidence. Câu hỏi fact/value có thể chờ Researcher; câu hỏi method hợp lệ chỉ thông báo và không chờ. Skills hướng dẫn phương pháp; guard nằm trong code, không do Skill thực thi.
3. [logos_exec/kernel.py](../../../capstone-projects/projects/logos/packages/exec/src/logos_exec/kernel.py) và [logos_exec/host.py](../../../capstone-projects/projects/logos/packages/exec/src/logos_exec/host.py) còn implementation kernel theo Study với namespace riêng cho Workspace. Tuy nhiên, tìm các import/reference production `logos_exec`, `KernelClient`, `KernelHost` trong `services/` và `packages/` không thấy Workspace management gọi kernel host; đường thực thi hiện tại của Workspace là SDK Docker sandbox như bảng trên. Vì vậy hình dùng nhãn **Sandbox execution**, không vẽ một kết nối agent tới kernel host chưa có trong code. Runner còn dùng `logos_exec.sandbox.DockerSandbox`; đó là đường runner riêng, không chứng minh Workspace agent dùng kernel host.

Sinh lại từ `diagrams/04-system-overview`:

```bash
python3 build_harness_core.py
/Applications/draw.io.app/Contents/MacOS/draw.io -x -f png -s 2 -b 20 -o Harness-Core-Architecture.png Harness-Core-Architecture.drawio
xmllint --noout Harness-Core-Architecture.drawio
git diff --check -- build_harness_core.py Harness-Core-Architecture.drawio README.md
```

Validation Harness Core: builder chạy thành công; `xmllint --noout` và `git diff --check` sạch. So sánh XML với bản trước xác nhận giữ nguyên toàn bộ geometry, styles, icon data, attach points, canvas 1580 × 1150, sáu tầng, 14 card và năm edge; helper không thay đổi. Cả 40 liên kết trong mục Harness Core trỏ tới file tồn tại.

PNG đã xuất bằng draw.io CLI và kiểm tra bằng mắt (2026-12-12). Bỏ Explore khỏi danh sách Workspace theo quyết định phạm vi Report 7.
