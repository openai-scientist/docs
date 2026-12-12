# Workspace lifecycle validation - 2026-12-12

Scope: only `diagrams/09-state-machine`. No file renamed, no commit and no PNG export. Other agents' changes outside this folder were left untouched.

## Checks executed

- Read the assigned diagram brief, folder rules, supplied system brief, final direction and UC map's New heading column. Checked actual statuses, transition preconditions and function names in the read-only product source.
- Regenerated the main editable file with `python3 diagrams/09-state-machine/build_state_diagrams.py` and its direct `build_state_v2.py` entry point; regenerated supporting pages with `python3 diagrams/09-state-machine/build_workspace_states.py`. Both finish without errors.
- `xmllint --noout` passes for both changed `.drawio` files.
- `python3 diagrams/09-state-machine/validate_states.py` passes on both files, all 11 pages. It reads product source via AST/SQL constraints, compares the lifecycle state sets, and checks unique IDs, valid edge endpoints, reachability, initial/final constraints, guarded choices, lowercase triggers and orthogonal connector styles.
- Regeneration is deterministic: rebuilding the same sources leaves the two editable graphs and Mermaid companion byte-identical. Running `fix_state_uml.py` on them does not replace current pages with historical content.
- Local Markdown links in the design inventory, rule and Mermaid companion resolve. `git diff --check -- diagrams/09-state-machine` passes. Existing PNGs are unchanged.

These are source, XML and graph checks, not backend integration tests or a claim that rendered labels cannot collide. A local draw.io CLI SVG attempt produced no output in this execution environment. Visual inspection and final PNG export remain with the controller, as required by the brief.

## Source-confirmed concerns

See [the design inventory](State-Machine-Diagrams-design.md#verified-implementation-differences-from-the-brief) for details:

1. `waiting_approval` is an Agent Session status, not a current Workspace Run status. It remains in the supporting Agent Session tab.
2. Link acceptance/decline is restricted to the requester; this verified rule overrides the receiving Workspace rule in the brief. The graphs show the target-pinning effect.
3. Project progress still derives from the legacy run table. The Project tab uses exact current database status values and shows normal dataset-backed paths. `archived_at` is a separate dimension, not another stored status.
4. Execution is target behaviour; the current Design-to-Execution product handoff is not yet registered. No scientific Execution status or completed integration is invented.

No unknown persisted status value remains in the edited lifecycles. The retained Authentication tab describes one sign-in attempt with conceptual states; it is explicitly not a User status machine.

Controller handoff: render all eight main tabs and three supporting tabs in draw.io, check labels and routing at report size, export PNG, then update the repository-wide changelog before any commit or PR. No report, changelog or outside-folder file was edited by this worker.
