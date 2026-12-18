# Physical database — BeyondAI-Scientist

Scope: **current-state**, source snapshot checked on 2026-12-17. [Database-Diagram.drawio](Database-Diagram.drawio) contains **92 tables, 975 columns and 128 declared foreign keys**, from the product's SQLAlchemy registry, cross-checked against the Alembic table inventory through the single head `20261215_0141`. Labels use report naming: PascalCase plural tables, PascalCase columns, and a surrogate `id` shown as the singular table name plus `ID`; the snapshot files keep the database names.

The existing blue table headers, row compartments, fonts, Crow's Foot edges and one-page layout grammar are retained. Long field/type columns are widened to fit their contents, and the table layout adds the Workspace/Skill group. Orthogonal routing uses the common 10 px grid so both top and bottom destination ports are reachable. No filenames or pages were renamed. Existing PNG/SVG exports are not refreshed by this task.

## Sources and storage boundaries

- [Model registry](../../../capstone-projects/projects/logos/services/management/src/management/db/models_registry.py) imports all current model modules. PostgreSQL type compilation preserves VARCHAR lengths, timestamp time zones, JSON versus JSONB and nullability.
- [Workspace models](../../../capstone-projects/projects/logos/services/management/src/management/workspace/models.py) and [Skill models](../../../capstone-projects/projects/logos/services/management/src/management/skills/models.py) supply the new tables.
- [Alembic versions](../../../capstone-projects/projects/logos/services/management/alembic/versions): `20261208_0107` creates workspaces, workspace_inputs, agent_sessions and study_records; `0110` creates the Skill Registry and pins; `0111` adds agent memory; `0112` adds Skill phases; `20261209_0131` adds Workspace model leases; `0132` fixes Workspace timestamp nullability; `20261210_0133` adds record event schema/correlation/causation; `20261212_0134` binds agent sessions to designs and plan revisions.
- Workspace Run, Link, Product, data/question handoffs and designs are objects/events within `study_records`, not additional SQL tables. Design assistant `design_id` is a string, not a foreign key to a nonexistent designs table. Input source Workspace/object references and record causation/actor identifiers are not drawn as FKs when the model declares none.
- Current migrations retain the legacy Research Run, Stage Run and PI tables. They remain in this physical schema. Their omission from the [Workspace conceptual model](../03-conceptual-erd/README.md) means they are outside that domain view, not that a migration dropped them. Execution targets are not added as fictional tables.

[Conceptual-ERD.drawio](Conceptual-ERD.drawio) is the existing domain companion, regenerated from [workspace_model.py](../03-conceptual-erd/workspace_model.py), with 38 entities and 46 relations. Its scope is transition; the physical table diagram is current-state.

## Rebuild

Run from the repository root with Python and SQLAlchemy available. The refresh imports only model modules; it does not load product configuration, connect to a database or execute migrations.

```sh
python3 diagrams/06-database/refresh_schema.py /path/to/capstone-projects/projects/logos
python3 diagrams/06-database/build_db_diagram.py diagrams/06-database/db-columns.txt diagrams/06-database/db-keys.txt diagrams/06-database/Database-Diagram.drawio
xmllint --noout diagrams/06-database/Database-Diagram.drawio diagrams/06-database/Conceptual-ERD.drawio
python3 diagrams/03-conceptual-erd/validate_erd.py
```

[db-columns.txt](db-columns.txt) stores `table|column|postgresql_type|nullable`. [db-keys.txt](db-keys.txt) stores `table|column|kind|referenced_table|referenced_column|on_delete|constraint_name`. PK/FK/UK tags may be combined; UK means participation in a unique constraint/index, including composite keys. Constraint names in the snapshot retain grouping. A connector leaves the FK's row and ends at a distinct point on the referenced table perimeter, preserving the original drawing convention; its tooltip identifies the exact referenced column and ON DELETE action. Perimeter attachment avoids stacking dozens of incoming references on the users.id row. Full column-level reference details remain in the source snapshot.

## Validation and limitations

- All 84 surviving migration table names match the registry. Models supply columns/types/nullability/keys; the migration check audits create/drop/rename operations, not a live upgraded database. No database or deployment schema was introspected.
- The regenerated diagram was checked against all 844 snapshot columns and all 117 FK references, including the referenced column in each tooltip. All declared primary-key and unique-key participation tags are checked.
- Builders completed without shared-lane fallback. XML and geometric checks passed for node overlap, distinct ports, orthogonal paths, paths through unrelated tables, shared segments and conceptual label collisions. `git diff --check` passed for these two folders.
- The drawing keeps the existing table-perimeter destination convention instead of changing the style to column-to-column endpoints. CHECK expressions, defaults, nonunique index definitions and index predicates remain in product models/migrations; this table/column/key diagram does not expand them into extra canvas notes.
- PNG export: draw.io's PNG export truncates this canvas (tile memory limit), so [Database-Diagram.png](Database-Diagram.png) is rendered from the draw.io SVG export with `rsvg-convert -z 1 -b white`.
