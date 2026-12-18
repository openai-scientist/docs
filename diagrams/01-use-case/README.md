# Figure 10 — Use Case Diagram

[Editable source](AI-Research-Experimentation-Platform-Use-Case.drawio), one page named `Use Case Diagram`. The file and page names are unchanged. This is the **target-state** BeyondAI-Scientist diagram for LOGOS Workspaces, with exactly 57 numbered use cases and nine functional groups from the [Report 7 UC map](../../deliverables/report7-logos-uc-map.md), using its “New heading” column.

The existing tall system boundary, white background, ellipse clusters, fonts and actor shapes are retained. Children extend their own “Manage …” hub with a dashed open arrow. Generalization is used only between actors. Group hubs carry `data-group-id` and the exact report group name; each numbered ellipse carries `data-uc-id`, `data-group-id` and `data-primary-actor`. Group associations indicate functional scope rather than an authorization matrix. Owner, Project Manager and requester conditions remain in metadata. No notes are placed on the canvas.

The five existing human actors remain User, Researcher, Project Manager, Reviewer and Platform Admin. The three existing supporting actors remain AI Provider, Literature & Evidence Sources and External Data Sources. AI Provider is qualified as Model Provider after checking the agent configuration. No supporting actor was added. Internal agent roles are not external actors.

The layout follows the supplied `uc-old.drawio`: straight, unarrowed actor associations terminate only at the nine “Manage …” hubs. Children form rings around their hub, with straight dashed open `«extend»` arrows and native edge labels. Neither relationship type has an edge router or waypoints. User, Project Manager and Researcher sit down the left side; Platform Admin and Reviewer sit on the upper and lower right, with supporting actors near their groups. Each actor occurs once. Actor generalizations follow the original outside-boundary grammar. The page remains 3700 × 4650 and the system boundary remains 2540 × 4250.

The 23 previous associations are consolidated into 18 group associations. Project Manager participation in Workspace work and Link decisions follows its Researcher generalization; detailed permissions and all 57 UC labels/metadata are retained. This changes presentation only.

## Scope and code evidence

Code was checked read-only in the sibling `capstone-projects/projects/logos` repository. The supplied Workspace brief and final direction govern target behaviour. The older handoff and legacy report Markdown were not consulted.

| Scope | Code evidence within the LOGOS repository | Limitation |
|---|---|---|
| Workspace creation, agent approvals and Skill upgrades | `services/management/src/management/workspace/router.py`: `create_workspace`, `decide_approvals`, `list_skills`, `upgrade_skill`; `skill_context.py` | Skills are pinned per Workspace; accepting an upgrade is explicit. |
| Workspace Runs | `workspace/runs_routes.py`: `start_run`, `finish_run`; `workspace/runs.py` | A Run is a bounded working session within a Workspace. |
| Data preparation and publication | `workspace/data/routes.py`: `decide_seal`, `preview_step`; `workspace/data/lifecycle_routes.py`: `approve_step`, `publish_revision` | Data Workspace prepares versioned data and a published handoff. |
| Question, hypotheses and literature | `workspace/question/routes.py`: `read_canvas`, `write_hypothesis`, `prepare_completion`; `workspace/question/agent.py` | Research Canvas and question handoff replace old pipeline decisions. |
| Experiment Design | `workspace/design/routes.py`: `create_design`, `ask_assistant`, `submit_design`, `approve_design`, `start_dry_run`, `review_step`, `run_critique` | Protocol lock requires Project Manager access. Methodologist, Skeptic and Critic reviews are internal. |
| Link decisions | `workspace/links_routes.py`: `request_link`, `decide_link`, `respond_link` | UC-43 assigns acceptance or decline to the requester, as enforced by the code; this overrides the Link rule in the brief. UC-48 is the Project Manager decision. |
| Execution, UC-38 through UC-41 | Supplied `logos-final.txt`, decisions D7/D9 and stage 4 | **Target behaviour:** recorded experiments, Result and claim label, independent recomputation/reproducibility, and one holdout opening after Protocol lock. A finished Execution Workspace implementation was not verified. |
| Release approval and sharing | `services/management/src/management/research/router/releases.py` | Existing APIs still operate on run packages. UC-52/53 are retained by the UC map; this diagram does not assert a completed Workspace release integration. |
| AI Provider | `packages/agent/src/logos_agent/config.py` and `__init__.py` | OpenAI Agents SDK through Model Provider, represented by the existing supporting actor. |

UC names are business labels from the map, not API identifiers. The remaining account, notification, Project, dataset, spending and administration labels retain their mapped meaning.

## Validation and export

- PASS: `xmllint --noout AI-Research-Experimentation-Platform-Use-Case.drawio`.
- PASS: XML checks against the pre-layout source: all 57 UC labels and metadata unchanged, nine groups, eight original actors, 57 extension relations, actor-only generalization, endpoint integrity and unchanged page/boundary dimensions.
- PASS: geometry checks: no overlapping ellipse bounds, no connector through an unrelated ellipse, and all 57 native extension labels clear of ellipse bounds, connector strokes and other labels. Every association terminates at a group hub; association and extension geometry has no waypoints or edge router. A temporary SVG geometry proof was visually inspected; this is not a native draw.io render.
- PASS: `git diff --check -- diagrams/01-use-case`.

There is no Python builder in this folder; the editable XML is the source. PNG export and final draw.io render inspection belong to the controller under the supplied brief. The existing `Use case.png` is unchanged and is not evidence of the updated diagram.
