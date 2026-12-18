# Rule: State Machine Diagram

## Current redraw scope (2026-12-12)

BeyondAI-Scientist Workspace lifecycles, **current-state** from product code. This rule supersedes the former Report 7 pipeline lifecycle rules in this folder. Execution scientific behaviour remains target-state in the supplied final direction; these diagrams do not invent Execution statuses.

- Keep both existing editable files: eight Report 7 tabs in `State-Machine-Diagrams.drawio`, three supporting tabs in `State-Machine-Workspace.drawio`. Replace content in place; preserve tab order and file names.
- Preserve the existing white background, black one-point outlines, Arial, rounded state boxes, initial dot, bullseye final, top-to-bottom flow and side branches. The main file uses its existing 12pt state/edge style; supporting pages use 12pt states and 11pt edges. No new outer frame or canvas title.
- Keep all drawing elements editable. No canvas notes. Explain scope and implementation gaps in [the design inventory](State-Machine-Diagrams-design.md), not on the canvas.
- State labels use exact persisted/returned status values for the object in scope. The retained email sign-in attempt is a conceptual authentication view, not `User.status`.
- Source: Review guide v1.3 section 4.1 (states, events, guard, accompanying action) and Report 3 guideline section 4.4 (event names the triggering actor, guard cites a BR code, UML notation).
- Label form: `Actor event [condition, BR-xx] / action`, e.g. `Manager rejects [reason given, BR-07]`. Actor is a LOGOS role (Researcher, Manager, Requester); event is a present-tense verb.
- Keep each label to at most two short lines: actor and event on the first, guard or action on the second. Write the guard only when a rule governs the transition, citing the BR from the report's Business Rules table. Write an action only when it has business meaning (`/ lock version`, `/ record deviation`).
- No code identifiers: no snake_case, function, variable or column names, and no comparison operators. Full code-level transitions stay in each edge's `transition-spec` attribute.
- Branches that leave one state get distinct events (`abandons`, `stops`, `marks failed`, `completes`).
- The label text and any position fix for every tab live in `state_labels.py`, which both builders apply.
- The actor/BR form is applied to the three Report 7 figures (Workspace Run, Protocol, Link). The other tabs are supporting views and still carry short event labels.
- Choice nodes carry a short question; outgoing labels are real guards with `[else]` for the remaining branch. No Yes/No aliases.
- A final node has no exits and means the depicted lifecycle has ended. Records remain in history. No final on a locked design that can have a later deviation.
- Orthogonal connectors, separate attach points, grid alignment and white label backgrounds. Keep labels clear of states, bends and nearby lines. Do not route through unrelated states.
- `waiting_approval` belongs to `AgentSession.status` in current code. `workspace.run` returns `running` until one of its four recorded endings. Keep these lifecycles distinct.
- Design Protocol shows the newest `Design.status`, not the lifecycle of a single historical version. Approval locks a **new** `committed` version; `approved` and `superseded` are historical object-version states in the supporting Workspace Object tab.
- Project archival is `archived_at`, separate from `Project.status`; do not fabricate an `archived` database status or require completion before archival.

## Rebuild and validate

```sh
python3 diagrams/09-state-machine/build_state_diagrams.py
python3 diagrams/09-state-machine/build_workspace_states.py
xmllint --noout diagrams/09-state-machine/State-Machine-Diagrams.drawio
xmllint --noout diagrams/09-state-machine/State-Machine-Workspace.drawio
python3 diagrams/09-state-machine/validate_states.py
git diff --check -- diagrams/09-state-machine
```

`build_state_diagrams.py` delegates to `build_state_v2.py`, which retains the approved sign-in drawing and regenerates the seven other main pages. `fix_state_uml.py` skips current pages rather than restoring obsolete content. `build_workspace_states.py` shares the Link lifecycle with the main builder. Mermaid is a generated text companion, not the geometry source.

Do not export PNG or modify files outside this folder for this task. The controller owns draw.io export and the repository-wide changelog. XML and graph checks do not constitute visual validation or backend integration tests.
