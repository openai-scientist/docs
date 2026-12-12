# Rule: one package diagram per codebase

- Standard: UML 2.5.1, existing white and black folder-package style, `pkg` frame, Arial, dashed dependencies with open arrowheads. No notes, extra titles, legends or status labels on the canvas. Labels are English; do not use em dashes.
- Keep `Package-Diagram.drawio` and `Package-Diagram.png` for backend `logos` only. Use `Package-Diagram-Frontend.drawio` and `Package-Diagram-Frontend.png` for `ai-research-platform-fe`. Both editable files come from `build_package_diagram.py`; `--frontend` selects the frontend diagram.
- The other codebase may appear only as one external package, connected with `«use» HTTP`. Do not expand its folders inside the diagram.
- Packages and dependencies come from code: frontend `src` folders and real route groups; backend source folders, `pyproject.toml` and the management import-linter contract. Do not add packages based solely on specifications.
- Frames represent real namespaces. Do not invent layers or apply `«layer»`. Usage dependencies use `«use»`, never `«import»`.
- Within management, preserve the existing rows and connect adjacent layers only. Preserve the backend layout and routing when splitting out the frontend.
- Frontend arrows must have concrete import evidence in README.md. A selected graph is allowed; omissions do not assert the absence of imports. Do not infer dependencies from folder order or naming.
- Packages containing members carry their names on their tabs; leaf-package names remain in their bodies.
- Connectors are orthogonal, avoid unrelated packages and terminate on the intended package.
- After each change: run both builder modes, `xmllint --noout` on both editable files, export both PNGs at scale 1.5 with border 20, and inspect the images. If export fails, record the exact failure and stale/missing PNG status in README.md; do not claim render validation passed.
- Treat both source codebases as read only. Never read `.env` files. This split changes files only in `diagrams/05-package`.
