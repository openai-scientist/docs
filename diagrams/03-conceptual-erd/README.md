# Conceptual ERD — BeyondAI-Scientist Workspaces

Scope: **transition**. The Workspace, Data, Question and Experiment Design concepts describe current product code checked on 2026-12-12. Experiment, Execution Run and Result describe the Execution target in the supplied final direction, D9 and Stage 4. They do not claim a finished Execution Workspace or new database tables.

The figures retain the existing white boxes, Arial, black orthogonal Crow's Foot edges, English relation labels and single page. There are no attributes, keys, canvas notes, new frames or titles. Filenames and page names are unchanged. Generated PNG/SVG previews are left for the controller to refresh; this task does not export PNG.

## Editable files

| File | Entities / relations | Purpose |
|---|---|---|
| [Conceptual](Entity-Relationship-Diagram-Conceptual.drawio) | 37 / 44 | Full domain view, four blocks per row |
| [Portrait](Entity-Relationship-Diagram-Conceptual-Portrait.drawio) | 37 / 44 | Same model, two blocks per row |
| [Business](Entity-Relationship-Diagram-Business.drawio) | 24 / 31 | Compact business view, vertical reading order |
| [Business Detailed](Entity-Relationship-Diagram-Business-Detailed.drawio) | 37 / 44 | Packed domain blocks |
| [Database folder conceptual view](../06-database/Conceptual-ERD.drawio) | 38 / 46 | Same detailed domain model in the existing companion file |

[workspace_model.py](workspace_model.py) is the checked local content model. [build_erd.py](build_erd.py) keeps the existing layout/router and styling; [build_business_erd.py](build_business_erd.py) generates the compact and detailed subsets. The previous frozen Platform model is superseded for this request.

## Source mapping

Product sources are read-only, under `capstone-projects/projects/logos` beside this repository.

- Project, membership, documents and dataset concepts: [projects/models.py](../../../capstone-projects/projects/logos/services/management/src/management/projects/models.py), [datasets/models.py](../../../capstone-projects/projects/logos/services/management/src/management/datasets/models.py), [connections/models.py](../../../capstone-projects/projects/logos/services/management/src/management/connections/models.py).
- Workspace, Study Record, pinned inputs and agent conversations: [workspace/models.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/models.py). Study Record means an immutable record entry with object version and hash; it is not a new per-object SQL table. Research Canvas is a projection of these objects, not another persisted entity.
- Workspace Run: [workspace/runs.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/runs.py). A working session is bounded by `run.started` / `run.finished` in the Study Record. Records outside any session remain possible. Execution Run is a separate target concept for one expanded experiment execution.
- Link: [workspace/links.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/links.py). A versioned request carries published products from a source Run to the next Workspace; acceptance creates pinned inputs. Inputs may also be external, so not every input refers to a Product.
- Product: [workspace/products.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/products.py) and [logos_data/product.py](../../../capstone-projects/projects/logos/packages/data/src/logos_data/product.py). The publication envelope identifies its producer, version, content and hash; it describes a data or question handoff. It is not a separate SQL table.
- Data Handoff, constraints, findings, holdout and exposure: [workspace/data/lifecycle.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/data/lifecycle.py), [logos_data/objects.py](../../../capstone-projects/projects/logos/packages/data/src/logos_data/objects.py). Exposure corresponds to the recorded `Look` objects. A connection is optional provenance of a dataset version, not a required parent of every dataset.
- Question, Hypothesis, Source Card, Literature Search and Question Handoff: [logos_question/objects.py](../../../capstone-projects/projects/logos/packages/question/src/logos_question/objects.py), [canvas.py](../../../capstone-projects/projects/logos/packages/question/src/logos_question/canvas.py), [workspace/question/store.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/question/store.py). The source class for Literature Search is `SearchRun`; it is separate from a Workspace Run. A question may have no hypothesis; stopped handoffs need not point to a selected Question object.
- Experiment Design, Protocol revisions, Design Review and Dry Run: [workspace/design/service.py](../../../capstone-projects/projects/logos/services/management/src/management/workspace/design/service.py), [logos_design/model.py](../../../capstone-projects/projects/logos/packages/design/src/logos_design/model.py). `Design` folds `design.protocol` events; each submitted/locked version holds a Protocol. Protocol is a value, not a SQL table. A Workspace can hold several designs.
- Skill, immutable Skill Version and workspace Skill Pin: [skills/models.py](../../../capstone-projects/projects/logos/services/management/src/management/skills/models.py).
- Cross-checks: [architecture review](../../../capstone-projects/projects/logos/docs/workspace-architecture-review.md), [handoff contract](../../../capstone-projects/projects/logos/docs/workspace-handoff-contract.md), [question method](../../../capstone-projects/projects/logos/docs/hypothesis-workspace-method.md), [frontend handoff](../../../capstone-projects/projects/logos/docs/frontend-handoff.md).

Current-code boundaries: ED to Execution has no registered Product/Link lifecycle yet. The supplied target describes Experiment expansion, saved manifests/predictions, independent recomputation, reproducibility and one holdout opening after lock. The conceptual figure models its objects without inventing a current SQL schema or adding an ED-to-Execution Link. Link acceptance is assigned to the requester in current code; the brief assigns it to the receiver. This actor difference does not change the entity relationships shown here.

The full view focuses on research work and handoff. Supporting configuration, spending, release and operation tables remain in the physical database diagram. The old Research Case, automated Research Run/Stage Run, pipeline decision gates and AI PI concepts are not carried forward into this Workspace domain model. Their continued presence in the legacy database is documented separately in the database folder.

## Regeneration

Run from the repository root; Graphviz `dot` must be installed.

```sh
python3 diagrams/03-conceptual-erd/build_erd.py
python3 diagrams/03-conceptual-erd/build_erd.py diagrams/03-conceptual-erd/workspace_model.py diagrams/03-conceptual-erd/Entity-Relationship-Diagram-Conceptual-Portrait.drawio --per-row 2
python3 diagrams/03-conceptual-erd/build_business_erd.py
python3 diagrams/03-conceptual-erd/build_business_erd.py --detail
python3 diagrams/03-conceptual-erd/build_erd.py diagrams/03-conceptual-erd/workspace_model.py diagrams/06-database/Conceptual-ERD.drawio --max-width 2000 --nodesep 0.75 --ranksep 1.0 --gap 60
python3 diagrams/03-conceptual-erd/validate_erd.py
```

Validation on 2026-12-12: all builders completed without label-clash warnings; all six changed `.drawio` files passed `xmllint --noout`. Geometry checks cover distinct attachment points, orthogonal routing, node overlap, transit through unrelated nodes, shared route segments and label collisions. This is XML/source/geometry validation, not a draw.io visual render check. The controller still needs to export and inspect the report images.
