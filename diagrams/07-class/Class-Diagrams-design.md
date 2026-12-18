# Class Diagrams — 8 tab theo nhóm feature

## 2026-12-12 — Workspace redraw and code audit

Product: **BeyondAI-Scientist**. The three replacement tabs are **current-state class structure** from the live product code. Execution behaviour is **target-state** from `logos-final.txt`: a locked Protocol expands Experiments into recorded analytical Runs, keeps manifests, predictions, metrics and logs, produces a Result with uncertainty and a claim label, independently recomputes metrics, checks reproducibility and opens the sealed holdout once after lock. This behaviour is not presented as a completed Workspace implementation. The other five diagrams remain **legacy design proposals**, retained exactly as requested and audited below. They are not certified as current-code class diagrams.

### Files and tab mapping

The editable file remains [Class-Diagram-Authentication-Account.drawio](Class-Diagram-Authentication-Account.drawio), with eight tabs in their existing order. No file was renamed. Stable page IDs are retained for report/controller references.

| Index (zero based) | Page ID | Previous subject | New tab | Classes / relations |
|---|---|---|---|---:|
| 3 | `research-run-orchestration` | Research Run | Workspace Run and Link | 8 / 7 |
| 4 | `research-engines` | Research Engines | Workspace Kinds and PhasePlan | 8 / 7 |
| 5 | `ai-principal-investigator` | AI Principal Investigator | Workspace Agent and Skill Registry | 8 / 9 |

The five retained tabs are Authentication & Account, Project Workspace, Data Management, Notifications & Integrations, and Administration & Monitoring. Their complete XML page blocks and their Mermaid sections are unchanged. Their original PNGs are unchanged. The three old-subject PNGs are stale previews pending controller export; this task creates no PNGs.

Content lives in [workspace_class_model.py](workspace_class_model.py), selected by [class_model.py](class_model.py). Each new classifier records its source path, source class and selected members. The existing [builder](build_class_diagrams.py) updates only these three XML pages and their [Mermaid sections](Class-Diagrams-Mermaid.md) by default or with `--workspace`. The five retained pages are never reserialized by this operation. The old `--drawio` option still rebuilds the entire legacy model and replaces the five hand-placed layouts; do not use it for this redraw. [build_authentication_account.py](build_authentication_account.py) remains a compatibility entry point to the same selective update, not a separate Authentication redraw.

Style stays the existing white UML compartments, black borders, Trebuchet MS/Verdana/Arial 16 px, bold centred class names, editable member rows and no outer frame or canvas notes. New content keeps the existing layered layout grammar; boxes resize to their members. New connectors have explicit orthogonal waypoints, separate attachment ports and white label backgrounds. No new palette, legend, class facade or stage inheritance hierarchy is introduced.

### Code sources and semantics

All product paths below resolve into the read-only sibling `capstone-projects/projects/logos` checkout. Sources were read on 2026-12-12; code identifiers are not inferred from old report prose.

- **Workspace kinds and phases:** [workspace/kinds.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/kinds.py), [workspace/phases.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/phases.py), and [logos_data/phase_plan.py](../../../capstone-projects/projects/logos/packages/data/src/logos_data/phase_plan.py). `WorkspaceKind` holds capabilities and an optional `PhasePlan`; its `phases` callback obtains `PhaseAccess`. `PhasePlan` reads `Row` values, selects `Phase` definitions and evaluates their `Output`, `Exit` and `Criterion` data. These are ordinary declared classes, not stage subclasses. Data and Question declare shared phase plans. Design uses steps of an individual design; the shared Workspace Phase API does not yet serve it. Execution is registered without a toolkit or phase plan. The four product modules in scope are Data, Question & Hypothesis, Experiment Design and Execution; registry presence alone does not prove functional implementation.
- **Workspace Run and Link:** [workspace/models.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/models.py), [workspace/runs.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/runs.py), [workspace/links.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/links.py), and [workspace/links_routes.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/links_routes.py). `Run` is a projection over its started/finished `StudyRecord` references. A Link is persisted as `link.request` records, not a declared `Link` class. The diagram therefore shows the actual request/decision/response schemas and their `Item` values alongside the records and pinned inputs. Isolated schemas have no invented association to records. Module-level functions `request_link`, `decide`, `revise`, `withdraw`, `respond`, `start_run` and `finish_run` are deliberately not drawn as methods of invented service classes. The protocol-level Run manifest in Execution target behaviour is distinct from this platform working-session `Run` projection.
- **Agent and Skill Registry:** [logos_agent/runtime.py](../../../capstone-projects/projects/logos/packages/agent/src/logos_agent/runtime.py), [logos_agent/skills.py](../../../capstone-projects/projects/logos/packages/agent/src/logos_agent/skills.py), [workspace/skill_context.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/skill_context.py), [skills/service.py](../../../capstone-projects/projects/logos/services/management/src/management/skills/service.py), and [skills/models.py](../../../capstone-projects/projects/logos/services/management/src/management/skills/models.py). `Runtime` retains an optional `SkillSource`. `WorkspaceSkills` implements that Python Protocol structurally, without explicit inheritance, and reads pinned registry entries. `Entry.skill` uses the real import alias `SkillRow` for `management.skills.models.Skill`; this distinguishes the persisted registry row from the SDK-facing `logos_agent.Skill` returned by the source. `WorkspaceSkillPin` binds a Workspace to a `SkillVersion`. Publishing, pinning and upgrading are module functions; no `SkillRegistry` class is invented. The shown public member signatures omit Python default expressions and keyword-only punctuation but retain all declared parameter names and types.

Nets with a hollow triangle are realization of the `SkillSource` Protocol; plain solid lines are associations; dashed open arrows are dependencies. The callback from `WorkspaceKind` to `PhaseAccess` is a dependency, not ownership. The other typed references and persistence foreign keys are associations, without a composition claim. `schema` identifies real Pydantic payload classes, `adapter` the integration classes, `interface` the Python Protocol. Types retain the source's Python spelling and `Mapped[...]` is unwrapped for display. Public Python fields use `+`. No hidden database operation is invented for a data class.

### Verified differences between target and implementation

- The supplied Platform brief describes one Workspace per module kind. Current code has no uniqueness constraint on `(project_id, kind)`; the frontend handoff and architecture review describe several research lines per module. The diagram does not claim that uniqueness constraint.
- `links.respond()` calls `_requester()`, so the requester accepts or declines after approval. This verified rule overrides the receiving Workspace rule in the brief; `LinkResponse` shows the actual payload.
- `Run.status` currently returns `running` until finished, then `completed`, `failed`, `stopped` or `abandoned`. `waiting_approval` belongs to `AgentSession.status` and is used by the busy guard; it is not currently returned as a separate `Run.status`. The class diagram does not invent a status enum.
- Design has no registered outgoing product for Design-to-Execution Link lifecycle. Execution's analytical Run, Result, recompute, reproducibility and single holdout-opening behaviour remain target behaviour; no invented implementation classifiers are added.

These findings agree with the current [architecture review](../../../capstone-projects/projects/logos/docs/workspace-architecture-review.md), [handoff contract](../../../capstone-projects/projects/logos/docs/workspace-handoff-contract.md), [Question method](../../../capstone-projects/projects/logos/docs/hypothesis-workspace-method.md) and [frontend handoff](../../../capstone-projects/projects/logos/docs/frontend-handoff.md). No legacy handoff or `report/*.md` was read for this redraw.

### Audit of the five retained diagrams

All retained class names were searched against declared top-level Python classes under the product's `services/*/src`, `packages/*/src` and `stages/*/src`. Domain sources were then checked for responsibility and representative fields. A same-named class elsewhere is not taken as confirmation. The table records material mismatches; it is not a statement that every legacy field or method matches. Keeping these tabs is an explicit preservation decision, not a current-state validation pass.

| Retained tab | Confirmed implementation evidence | Unverified or conflicting legacy class design |
|---|---|---|
| Authentication & Account | [identity/models.py](../../../capstone-projects/projects/logos/services/management/src/management/identity/models.py) declares `User`, `AuthSession`, `EmailOtp`; [identity/router/auth.py](../../../capstone-projects/projects/logos/services/management/src/management/identity/router/auth.py) implements sign-in through module functions; [core/sessions.py](../../../capstone-projects/projects/logos/services/management/src/management/core/sessions.py) handles principals/session guards. | `AuthenticationController`, `AuthenticationService`, `AccountService`, `AuthorizationService`, `GoogleIdentityProvider`, `EmailDelivery`, `IdentityLink`, `Membership`, `RoleGrant` are not declared implementation classes. The pictured `Session` is not the identity model's `AuthSession`; identical generic names in other packages do not establish equivalence. |
| Project Workspace | [projects/models.py](../../../capstone-projects/projects/logos/services/management/src/management/projects/models.py) declares `Project`, `ProjectMembership`, `ProjectFile`, `NotificationPreference`; [projects/service.py](../../../capstone-projects/projects/logos/services/management/src/management/projects/service.py) declares `ProjectAccess`; [access/service.py](../../../capstone-projects/projects/logos/services/management/src/management/access/service.py) declares `require_project_access`. | `ProjectController`, `ProjectService`, `MembershipService`, `InvitationService`, `DocumentService`, `ProjectStatus`, `Membership`, `Invitation`, `ActivityProjection` are not current classes. `Project.project_template_id` and the pictured `Membership` fields do not match these models. The retained tab's name refers to the old project feature group; actual module Workspaces are shown in the new Run and Link tab. |
| Data Management | [datasets/models.py](../../../capstone-projects/projects/logos/services/management/src/management/datasets/models.py) declares `Dataset`, `DatasetVersion`, `DataUseGrant`; [connections/models.py](../../../capstone-projects/projects/logos/services/management/src/management/connections/models.py) declares `DataConnection`; [connectors/__init__.py](../../../capstone-projects/projects/logos/services/management/src/management/connections/connectors/__init__.py) declares `ConnectorFactory` as a Protocol with `__call__`. | `DataController`, `DataService`, `DatasetVersionService`, `SourceConnector`, `DataVersionRef`, `DataFileVersion` are not implementation classes. The persisted source is `DataConnection`, not the connector Protocol. Generic `DataSource` classes in other packages do not validate this persistence view. |
| Notifications & Integrations | [projects/models.py](../../../capstone-projects/projects/logos/services/management/src/management/projects/models.py) declares `Notification`, `NotificationEmail`, `NotificationPreference`; [notifications/service.py](../../../capstone-projects/projects/logos/services/management/src/management/notifications/service.py) contains notification functions. | `CollaborationController`, `NotificationService`, `NotificationPreferenceService`, `CommentService`, `ReviewService`, `DecisionService`, `DeliveryAttempt`, `Discussion`, `ReviewComment`, `Membership` are not declared classes. Real `Notification` uses `recipient_user_id`, not `user_id`, and has no `last_event_position`. `NotificationPreference` has no `status` field. |
| Administration & Monitoring | [identity/router/users.py](../../../capstone-projects/projects/logos/services/management/src/management/identity/router/users.py), [research/router/admin_models.py](../../../capstone-projects/projects/logos/services/management/src/management/research/router/admin_models.py), [monitoring/models.py](../../../capstone-projects/projects/logos/services/management/src/management/monitoring/models.py) and [audit/models.py](../../../capstone-projects/projects/logos/services/management/src/management/audit/models.py) implement users, credentials, monitoring and audit. | `AdministrationController`, `AdministrationService`, `SecretService`, `MonitoringService`, `ModelProvider`, `IdentityService`, `ApprovalService`, `ModelOffering`, `CredentialRef`, `CredentialBinding`, `CredentialLease`, `RunAttempt`, `RunTimelineEntry`, `UsageEvent` are not current implementation classes. Live credential types include `ModelProfile`, `CredentialVersion`, `IntegrationSecret`. `AuditEvent` has `actor_user_id` and `created_at`, not the pictured `user_id` and `time`. |

### Validation of this redraw

Run from the docs repository root:

```sh
python3 diagrams/07-class/build_class_diagrams.py --workspace
xmllint --noout diagrams/07-class/Class-Diagram-Authentication-Account.drawio
python3 diagrams/07-class/validate_workspace_classes.py --source-root '/Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos'
git diff --check -- diagrams/07-class
```

Builder and XML parsing pass. The [validator](validate_workspace_classes.py) checks eight tabs, 24 new class appearances, all selected source fields and operation signatures, the `SkillRow` import alias, 10 px box alignment, text widths, box overlap, orthogonal paths, transit through unrelated boxes and shared connector segments. All three new pages pass these checks. Five retained XML pages and Mermaid blocks were compared byte for byte against HEAD, and a second build produces identical output. These checks do not verify rendered connector-label placement.

A draw.io CLI SVG render was attempted in `/private/tmp`; the application exited with code 134 and produced no SVG. **Visual render validation remains pending with the controller**, as does PNG export and insertion into the report. No render pass is claimed. The old PNGs are intentionally untouched.

---

The sections below are historical design records. Their class inventories, source priority and regeneration instructions do not override the Workspace redraw and audit above.


## Cập nhật 2026-11-03 — đồng bộ với sequence IV.3

Nội dung class giờ nằm ở [class_model.py](class_model.py); [build_class_diagrams.py](build_class_diagrams.py) sinh cả file draw.io và [Mermaid](Class-Diagrams-Mermaid.md) từ cùng model. Lý do: 75/78 sequence gọi operation không có trong class (130 message dạng câu mô tả, 17 operation thiếu, 8 lifeline không có class). Class phải có thêm khoảng 130 operation, hộp cao gấp 2–3 lần, nên bố cục thủ công cũ không còn dùng được. Builder mới dàn theo hàng: controller → service (kèm class của nhóm khác, chỉ vẽ tên) → helper/external → entity/enumeration. Thứ tự trong hàng theo barycentre của các quan hệ; quan hệ giữa hai hàng đi qua làn riêng trong khoảng trống; quan hệ nhảy hàng đi qua hành lang trống giữa các hộp.

Quyết định đã chốt khi rà IV.3 (bước 1) được đưa vào class: Charter, Consultation (AI PI); NotificationEmail và EmailStatus (state Notification Email); MonitoringAlert và AlertState (state Monitoring Alert); LocalNodeStatus (state Local Node); WaitingReason/EndingOutcome theo FR-21 (hết token budget thì chờ budget review). Class mới cho các sequence đã vẽ: ResearchCaseService, LiteratureController/LiteratureService/LiteratureBase, LockService, ReviewerPersona, MakerPersona, ScholarlySource, IsolatedExecutor, LocalNodeAgent, ReviewService, BenchmarkService/BenchmarkRun, ModelProvider. `Envelope` đổi thành `ConfirmatoryResults` theo thuật ngữ disclosure. Thao tác `pushUpdate(event)` có ở các controller nhận cập nhật từ luồng hệ thống.

| Tab | Classifier (trong đó chỉ vẽ tên) |
|---|---:|
| Authentication & Account | 11 (0) |
| Project Workspace | 17 (4) |
| Data Management | 22 (5) |
| Research Run Orchestration | 22 (6) |
| Research Engines | 27 (4) |
| AI Principal Investigator | 17 (3) |
| Notifications & Integrations | 17 (2) |
| Administration & Monitoring | 18 (2) |

**Chỉnh tay 2026-11-03:** người dùng import [Mermaid](Class-Diagrams-Mermaid.md) vào draw.io và tự sắp bố cục cho cả 8 tab; file draw.io từ đây là bản chỉnh tay (mỗi tab giữ `mermaidData` để mở lại bằng Mermaid). Sau khi import đã sửa ký hiệu UML ngay trên file, không đổi bố cục: operation ghi `name(args) : Type`, `∗`/`#95;` trả về `*`/`_`, dependency dùng mũi tên mở, realization dùng tam giác rỗng, nền nhãn quan hệ trắng; thêm lại 4 operation và 2 class tham chiếu (AuthenticationService ở Project, GoogleIdentityProvider ở Data) đã có trong model nhưng thiếu trong bản import. [build_class_diagrams.py](build_class_diagrams.py) mặc định chỉ ghi Mermaid; `--drawio` sinh lại draw.io và sẽ xoá bố cục chỉnh tay. Lưu ý: mở lại tab bằng hộp thoại Mermaid của draw.io cũng ghi đè các sửa ký hiệu trên.

Các mục bên dưới là lịch sử thiết kế trước 2026-11-03; bố cục và số classifier trong đó không còn đúng với file hiện tại.


## Artifact

File editable chung: [Class-Diagram-Authentication-Account.drawio](Class-Diagram-Authentication-Account.drawio). Giữ tên artifact đã dùng để người dùng tiếp tục mở cùng file; nội dung hiện có cả tám nhóm, không chỉ Authentication. Mỗi tab là một Class Diagram, không phải Sequence hoặc Activity Diagram.


| Tab                              | PNG riêng                                           | Classifier | Nguồn chính trong Report7                                                                   |
| -------------------------------- | --------------------------------------------------- | ----------: | ------------------------------------------------------------------------------------------- |
| Authentication &amp; Account     | [PNG](Class-Diagram-Authentication-Account.png)     | 11         | IV 3.1; III 3.2; [thuyết minh chi tiết](Authentication-Account-design.md)                   |
| Project Workspace                | [PNG](Class-Diagram-Project-Workspace.png)          | 12         | IV 3.2, §2.1.1; III 3.3; FR-04–08, FR-111, FR-153, FR-263                                   |
| Data Management                  | [PNG](Class-Diagram-Data-Management.png)            | 15         | IV 3.3 và phần Local Node FE-12; III Data Management; FR-09–12, FR-80–87, FR-110, FR-112    |
| Research Run Orchestration       | [PNG](Class-Diagram-Research-Run-Orchestration.png) | 13         | IV 3.4, Budget FE-13, Dossier FE-14, Cross-Cutting Behavior; FR-13–24, FR-88–98, FR-262–266 |
| Research Engines                 | [PNG](Class-Diagram-Research-Engines.png)           | 15         | IV 3.5 và phần FE-07–11; FR-37–78, FR-113–137, FR-270                                       |
| AI Principal Investigator        | [PNG](Class-Diagram-AI-Principal-Investigator.png)  | 12         | IV 3.6; FR-25–36, FR-147–150, FR-262–266                                                    |
| Notifications &amp; Integrations | [PNG](Class-Diagram-Notifications-Integrations.png) | 12         | IV 3.7; III Notifications/Project settings; FR-29, FR-99–100, FR-264                        |
| Administration &amp; Monitoring  | [PNG](Class-Diagram-Administration-Monitoring.png)  | 11         | IV 3.8; FR-101–105; NFR-09, NFR-24                                                          |


Nguồn chính là `C:/Users/ADMIN/Downloads/xFA26SE115_Report7.md` do người dùng cung cấp, snapshot SHA256 `8618EB8123E0A3D259C9E5F5BA97F9E29602534AE3503B2AAA25E0D2E5EB232D`. Đối chiếu [Report IV trong repo](../../report/04-software-design-document.md) về entity, quan hệ và flow; [Report III](../../report/03-software-requirements-specification.md) về requirement. Không sửa file trong Downloads hoặc placeholder của report.

## Cách đọc và phạm vi đề xuất

Các slot Class Diagram trong Report7 còn trống. Controller/service, một số entity phụ, tên field, chữ ký operation và kiểu dữ liệu là **thiết kế đề xuất để duyệt**, không phải tên lớp hoặc API đã xác nhận trong implementation. Không suy ra runtime, deployment hoặc kiểm thử nghiệp vụ từ sơ đồ.

- `«controller»`: điểm vào, đại diện trách nhiệm điều phối request.
- `«service»`: logic nghiệp vụ hoặc trách nhiệm xử lý.
- `«entity»`: đối tượng dữ liệu trong view thiết kế. Audit/health/metric snapshot và các cấu hình phụ là biểu diễn đề xuất từ hành vi report, không khẳng định có bảng tương ứng.
- `«external»`: dịch vụ ngoài; không chốt SDK hoặc nhà cung cấp cụ thể.
- `«enumeration»`: tập giá trị. RunState gồm `running`, `waiting`, `ended`; lý do chờ và kết quả kết thúc nằm ở field riêng. Không biến từng waiting reason thành một state cấp cao khác.
- Nét đứt, mũi tên mở: dependency từ bên sử dụng tới bên được dùng. Nhãn mô tả trách nhiệm, không phải thứ tự xử lý. Nét liền: association hoặc composition, kèm multiplicity hai đầu; thoi đặc nằm ở phía toàn thể. Nét đứt, tam giác rỗng: realization hướng tới interface. Composition được mô hình hóa theo [Mermaid](Class-Diagrams-Mermaid.md) và các giả định bên dưới.
- Entity dùng chung chỉ hiện phần liên quan từng nhóm; tên và ý nghĩa không đổi giữa các tab. HandOffObject là tên view chung cho các object có version/hash/state, không khẳng định implementation có một superclass hoặc một bảng dùng chung.
- DTO/value type trong signature được lược khỏi hộp để giữ trọng tâm: `*Input`, `*Ref`, `Map`, `Table`, `CheckResult`, `Secret`, `Aggregate`, `Action`, v.v. Chúng là kiểu khái niệm, chưa phải schema API. Các kiểu domain như LiteratureBase/ResearchPattern được nhắc qua operation hoặc version reference, không mở thêm tab ngoài tám nhóm yêu cầu.
- Các class phụ được đề xuất gồm Invitation, Document, ProjectIntegration, NotificationPreference, SealedSecret, HealthSnapshot, OperatingMetrics và Export. Chúng cụ thể hóa hành vi đã mô tả, không bổ sung quyền hoặc chức năng nghiệp vụ mới.

## Quan hệ và ký hiệu — 2026-10-30

Theo yêu cầu mới về bố cục trên xuống và trải ngang, cả tám tab đã được sắp lại: controller ở trên khi tab có controller, các service/interface dàn ngang bên dưới, entity và enum đặt ở vùng dưới theo cụm liên quan. Research Engines không có controller nên bắt đầu bằng hàng service; một số adapter hoặc entity phụ nằm gần lớp liên quan để không bịa thêm tầng. Các đường dài được đi vòng khi cần tránh class, các nhánh còn lại ưu tiên nối thẳng.

Theo [Mermaid](Class-Diagrams-Mermaid.md), diagram dùng sáu composition: User–AuthSession, Project–ProjectSettings, Dataset–DatasetVersion, Run–StageRun, Dossier–Approval và Lock–Envelope; thoi đặc ở đầu toàn thể. Đây là các lựa chọn mô hình hóa đề xuất về sở hữu/vòng đời, không phải yêu cầu xóa cascade. Report chưa xác định đầy đủ vòng đời khi xóa cho mọi cặp; DatasetVersion và StageRun hiện có `RESTRICT` trong backend và lịch sử/version cần được bảo toàn. `DecisionInboxItem`–`DecisionLogEntry` vẫn là association vì vai trò lịch sử/audit chưa chốt. Project–ProjectSettings có thêm căn cứ từ Report IV §2.1.1 và model `ProjectSetting` của backend.

Sau khi xem trực tiếp bốn tab Class của mẫu GreenLens, bảy tab Authentication, Project, Data, Run, AI PI, Notifications và Administration dùng một số dependency chéo thẳng để các nhánh tỏa tự nhiên, thay cho hành lang vuông lặp lại. Các đường còn lại giữ tuyến thẳng hoặc gấp khúc theo không gian và tránh hộp; Research Engines giữ bố cục hiện có. Chỉ thay đường và vị trí nhãn, không đổi class, nội dung hay loại/chiều quan hệ.

Điều chỉnh tiếp sáu đường gấp tại Authentication, Data và Administration thành đường chéo, gồm `checks platform rights` theo ảnh phản hồi; đặt lại multiplicity cho association chéo User–AuthSession. Ba tuyến vòng còn lại tránh class hoặc các nhánh trung gian. Không đổi nội dung hoặc ngữ nghĩa của các đường.

Builder khai báo tường minh loại cho từng connector, không suy loại từ multiplicity. Các đường controller/service và tác vụ đọc, tạo hoặc xử lý được giữ là dependency ở mức thiết kế đề xuất; chúng không chứng minh implementation giữ hay không giữ tham chiếu. Khi thiết kế chi tiết xác nhận liên kết cấu trúc hoặc ownership/vòng đời, cần đối chiếu lại trước khi đổi ký hiệu.

Tab Data Management bổ sung `ConnectorFactory` và `Connector` dưới dạng interface, cùng `GoogleSheetsConnector` đại diện một implementation. `GoogleSheetsConnector` → `Connector` là realization cấu trúc (Python `Protocol`, không đòi kế thừa tường minh); factory trả về contract, còn `DataService` dùng factory trong flow import. Report IV 3.3 mô tả import từ kết nối được ủy quyền nhưng không quy định tên các class này: đây là chi tiết thiết kế bổ sung đối chiếu code, không phải thay đổi requirement. Nguồn code: [Connector protocol](../../../capstone-projects/projects/logos/services/management/src/management/connections/connectors/base.py), [factory](../../../capstone-projects/projects/logos/services/management/src/management/connections/connectors/__init__.py), [Google Sheets implementation](../../../capstone-projects/projects/logos/services/management/src/management/connections/connectors/google_sheets.py) và [dataset service](../../../capstone-projects/projects/logos/services/management/src/management/datasets/service.py). Chữ ký được biểu diễn ở mức UML, chuyển snake_case sang camelCase và `AsyncContext` là cách rút gọn kiểu async context manager; không coi đó là API public. Không thêm repository riêng vì phần service được khảo sát dùng SQLAlchemy `AsyncSession` trực tiếp, chưa có repository tương ứng cần biểu diễn. Các connector khác được lược khỏi view, không có nghĩa chỉ hỗ trợ Google Sheets.

Trong tab AI Principal Investigator, association `DecisionInboxItem`–`DecisionLogEntry` đặt `1` ở đầu inbox và `0..1` ở đầu log: một inbox item có tối đa một log khi đã quyết định, còn log được nối theo quan hệ này gắn với một inbox item. Căn cứ [Report IV §2.1.3](../../report/04-software-design-document.md). Điều này mô tả association đang vẽ, không khẳng định mọi log hệ thống đều thuộc một inbox item.

Tab Authentication giữ nguyên class, thành viên, ID và nhãn đã được người dùng duyệt. Kích thước hộp được cập nhật cùng toàn bộ tám tab theo yêu cầu mới dưới đây.

Kích thước class không còn dùng chung một chiều rộng: builder đo tên/stereotype bằng Arial Bold 19 và các dòng thành viên bằng Arial 17; chừa tổng đệm 48 px cho header, 32 px cho thành viên, làm tròn chiều rộng lên 10 px và giữ tối thiểu 190 px. Chiều cao vẫn theo số dòng, giữ nguyên nội dung và cách xuống dòng. Entity/enum ít nội dung gọn hơn service/controller. Khi thay chiều rộng, giữ tâm hộp để bảo toàn cụm, cập nhật chiều rộng các ngăn, port trên/dưới, waypoint liên quan và vị trí nhãn/multiplicity. Thay đổi này áp dụng cả Authentication và Research Engines; cả tám PNG được xuất lại.

Sáu tab Project Workspace, Data Management, Research Run Orchestration, AI Principal Investigator, Notifications &amp; Integrations và Administration &amp; Monitoring giữ hướng đọc gọn trái → phải nhưng dùng tọa độ riêng theo từng cụm quan hệ, thay lưới hàng/cột cách đều. Project/Membership và Dataset/Version giữ các entity dùng chung gần nhau; Invitation/Document, local execution/release, proposal/metrics được đặt thành cụm có cao độ và khoảng cách khác nhau. BudgetLedger nằm dưới BudgetService, NotificationChannel dưới IntegrationService; EngineSettings và ba kết quả monitoring tách thành các nhánh riêng. Khoảng cách dọc được thu lại sau render để tránh tăng khoảng rỗng. Canvas tự vừa phạm vi hộp; port và waypoint được tính lại theo tọa độ mới. Nhánh controller vẫn có nhãn trên đoạn ngang cuối, không đặt chữ giữa hai hành lang song song.

Authentication và Research Engines giữ nguyên trong lượt chỉnh sáu tab này. Research Engines đã có bố cục riêng theo cụm: HypothesisSet dưới HypothesisEngine, review sát PaperPack và nhánh Harness–Lock–Envelope phía dưới. Chỉ giữ căn thẳng tại nơi giúp nối trực tiếp, không xê dịch ngẫu nhiên từng hộp. So sánh trước/sau cho cả tám tab xác nhận ID, tên class, thành viên, nhãn, source/target và chiều quan hệ giữ nguyên; chỉ đổi hình học/port/waypoint/kiểu nhãn trên sáu tab được yêu cầu.

## Quy tắc nghiệp vụ giữ khi đọc thiết kế

Các nhánh từ controller đặt nhãn phía trên đoạn ngang cuối trước class nhận, không tự căn giữa toàn bộ polyline. Nhãn rộng 130–140 px và có thể xuống dòng, tâm nhãn lệch lên 28 px; tránh che hai hành lang dọc gần nhau. Nhãn dài trên các quan hệ ngang khác rộng 140 px, lệch lên 25 px. PNG được export lại sau mỗi thay đổi bố cục để kiểm tra vị trí thực tế.

Điều chỉnh tiếp theo cho chữ sát entity: multiplicity của toàn bộ association được neo cách endpoint 20 px thay vì tỷ lệ cố định theo tổng chiều dài; với đường ngang lệch xuống 10 px, đường dọc lệch trái 20 px để số nằm sát cạnh đường. Tên quan hệ của association dọc đặt bên phải đường để không đụng số; không đẩy multiplicity ngang quá xa. Trong Authentication, `checks access` được dịch sang trái tuyến vòng ngoài để không che AccountService. Chỉ thay vị trí nhãn, giữ nguyên class, đường nối và nội dung multiplicity. Authentication vì vậy giữ hình học class/edge đã duyệt nhưng vị trí nhãn được cập nhật theo phản hồi mới này. Đã export lại bảy PNG bị ảnh hưởng; tab Administration không có multiplicity nên không cần export lại.

- **Project:** không xóa PM hoạt động cuối cùng; archived là read-only; thay đổi quan trọng có audit; invitation hết hạn bị từ chối. ProjectSettings giữ review policy, monthly budget, preset và pinned wait deadline. Document là phần quản lý tài liệu của workspace, không thay PaperPack hay Dossier.
- **Data:** mỗi lần upload/import tạo version bất biến có hash; không preview/download raw local data. Local jobs cần kiểm hash và isolation. Release gate theo thứ tự firewall → rounding → disclosure → differencing → probe budget; release log append-only. Credential chỉ biểu diễn bằng SecretRef.
- **Run:** tối đa một active run/project; pipeline dataset_first; thay case đã xác nhận tạo amendment. Cancel từ mọi state trừ ended; upstream version mới làm downstream stale. Dossier chỉ tham chiếu accepted versions; approval không mang sang version mới; export phải có approved Dossier và pinned authorization. HandOffObject/Export trong tab là view rút gọn, không chứng minh toàn bộ reference graph.
- **Engines:** đủ năm engine và năm output chính. Split phải chờ người dùng xác nhận; lựa chọn hypothesis/primary và lock là pinned. Verdict/fitness/grade/claim ceiling do code tính. Envelope chỉ unseal khi đủ điều kiện; review độc lập và tối đa hai vòng. Harness/IndependentReviewService là trách nhiệm dùng chung dù chỉ vẽ một số dependency đại diện để tránh dày đường; không có nghĩa các engine khác được bỏ check/review. `requestUserLock` và `requestUnseal` là yêu cầu, không phải engine tự quyết thay user.
- **AI PI:** floor/override/preset/ceiling cùng áp dụng; AI PI chỉ quyết tạm non-pinned khi đúng điều kiện autopilot/away, không quyết pinned và không tự kết thúc run. Hết pinned deadline thì DecisionService đóng unanswered và kết thúc with_gaps. Overturn kéo theo undo dependent work và stale; metric chỉ đề xuất nâng level, không tự thay policy. Operation trong class không thay thế các guard này.
- **Notifications:** external notice chỉ dành cho blocking pinned và spending; recipient phải có quyền trả lời. Reminder pinned tới Researcher tạo run và PM; spending tới PM. Preference không nới rộng ngoại lệ thông báo ngoài. Comment luôn có anchor và quyền project.
- **Admin:** metadata của project không đồng nghĩa quyền đọc nghiên cứu. Secret không xuất hiện trong prompt/log/output. Thiếu model/key kết thúc failed_technical, không sinh sample output. Metric availability chưa có được giữ là unknown, không hiểu là zero chỉ vì field có kiểu số.

Các caption Sequence cũ như Answer Gate/Charter/Consultations/Reviewer Queue trong file xuất không được dùng để khôi phục flow đã bỏ khi không khớp requirement và phần thiết kế hiện hành. FE-18 JFE (Could, after MVP) và FE-19 method comparison (Should, after MVP) vẫn là phạm vi tương lai theo snapshot nguồn, không được đưa thành chức năng MVP qua các tab này.

## Tái tạo và export

Builder cần Python với Pillow và font Windows `C:/Windows/Fonts/arial.ttf`, `arialbd.ttf`. [build_authentication_account.py](build_authentication_account.py) chỉ còn là entry point tương thích; [class_diagram_pages.py](class_diagram_pages.py) đã ngưng dùng.

```powershell
python diagrams/07-class/build_class_diagrams.py            # chỉ Mermaid
python diagrams/07-class/build_class_diagrams.py --drawio   # ghi đè bố cục chỉnh tay
python <drawio-skill>/scripts/validate.py diagrams/07-class/Class-Diagram-Authentication-Account.drawio --strict --score
```

Export từng tab bằng draw.io CLI `-x -f png -s 1 -b 20 -p <1..8>`; tên PNG theo bảng trên (`Class-Diagram-<Tab>.png`). Dùng scale 1 vì canvas rộng 2600–4400 px.

## Validation — 2026-10-29

- Sau lượt co chiều rộng theo nội dung: bảo toàn graph 8 tab/98 classifier và toàn bộ text; builder tái tạo ổn định, validator 0 errors/0 warnings (score 0). Xuất và xem lại tám PNG; kiểm tra ngăn vừa hộp, chữ đủ khoảng đệm, tuyến không xuyên hộp không liên quan và multiplicity vẫn gần endpoint.
- Sau lượt bỏ lưới đều trên sáu tab: builder tái tạo ổn định; validator 0 errors/0 warnings, score 0. Đã xuất và xem đủ sáu PNG, kiểm tra tuyến vuông góc không xuyên hộp class không liên quan, bảo toàn nội dung graph 98 classifier; Authentication và Research Engines giống hệt trước lượt sửa này.
- Builder tái tạo file 8 tab, 98 classifier, không placeholder rỗng. Kiểm tra page ID/cell ID, source/target, nhãn quan hệ, geometry và tính lặp lại của builder.
- Validator chung: **0 errors, 0 warnings, score 0** cho file nhiều tab.
- Đã xuất và xem PNG riêng của cả bảy tab mới; ảnh Authentication đã duyệt giữ nguyên. Kiểm tra chữ không bị cắt, port/đường nối, nhãn và overlap; không chỉ dựa vào XML syntax.
- Sau lần chỉnh bố cục trái → phải gọn hơn: xuất lại và kiểm tra trực quan sáu PNG bị ảnh hưởng; validator chung tiếp tục báo 0 errors/0 warnings, score 0. So sánh danh sách cell/value/source/target trước và sau layout xác nhận không thay nội dung hoặc loại bỏ quan hệ; file vẫn đủ tám tab/98 classifier. Controller dùng port theo từng nhánh; các đoạn đi lên và đi xuống dùng phần hành lang tách nhau, không gộp các quan hệ.
- Đã thử GreenLens `--package --strict`: profile này đòi đủ ERD/architecture/Use Case/Sequence/Class và nhận diện tên tab theo convention riêng; nó báo missing-family/unknown-page cho bộ chỉ có Class với tên nhóm feature. Không coi đây là kết quả pass; không áp dụng gate full GreenLens package cho artifact này. Dùng inventory 8 tab/class vocabulary và validator chung để kiểm tra phạm vi thực tế, không thêm các diagram khác chỉ để đáp ứng profile không phù hợp.
- Link local và `git diff --check` được kiểm tra. Chưa chèn ảnh vào Word, chưa kiểm tra in A4 hoặc xác nhận implementation/runtime. Khổ ngang, không frame/legend là lựa chọn người dùng đã chốt để xem diagram.

## Phạm vi Local Node trong phiên bản hiện tại (2026-10-30)

Theo xác nhận của người dùng, Local Node chưa triển khai. `LocalNode`, `LocalNodeService` và các quan hệ local work trong tab Data Management hiện mô tả thiết kế dự kiến từ Report7, không phải phần đã giao. Việc chúng xuất hiện trong Class không bắt buộc phải có State Diagram. Theo yêu cầu mới, bộ [State Diagram hiện tại](../09-state-machine/State-Machine-Diagrams-design.md) khôi phục vòng đời Local Node pairing và nhánh chờ node_offline của Run dưới dạng thiết kế dự kiến, không xác nhận chức năng đã triển khai. Ghi chú này không tái sinh hay sửa các lớp/quan hệ trong editable Class và không ghi đè nội dung Class đang được chỉnh sửa.
