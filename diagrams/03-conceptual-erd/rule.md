# Rule: Conceptual ERD — BeyondAI-Scientist Workspaces

- Scope: transition. Current Workspace, Data, Question and Design concepts come from product code. Experiment, Execution Run and Result follow the supplied Execution target. Exact source mapping and limitations are in [README.md](README.md).
- Keep the existing files/pages and Crow's Foot style: white 160 × 40 boxes (existing 240 px hub treatment where needed), Arial, black orthogonal lines, English relationship labels. No attributes, PK/FK, canvas notes, lanes, colors, title or legend.
- Edit [workspace_model.py](workspace_model.py), then regenerate through [build_erd.py](build_erd.py) and [build_business_erd.py](build_business_erd.py). Do not reload the superseded frozen Platform model for this redraw.
- The full domain view has 37 entities and 44 direct relations; the compact business subset has 24 entities and 31 relations. Keep Workspace Run distinct from the Execution Run target.
- Cardinalities: `1:N` `||—o<`, `N:1` `>o—||`, `1:1` `||—||`, `1:0..1` `||—o|`, `N:0..1` `>o—o|`, `N:N` `>o—o<`.
- Lines must not cross entities, share segments or reuse an attachment point. Crossings are allowed. Labels must stay clear of other routes, nodes and labels.
- Rerun builders, `xmllint --noout` on changed sources and [validate_erd.py](validate_erd.py). The controller exports PNG; do not export PNG in this task.
