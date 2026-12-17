"""Refresh the PostgreSQL model snapshot without a database, configuration or secret files.

Usage: python3 refresh_schema.py /path/to/logos
Imports only Alembic's model registry. Audits the table inventory against create/drop/rename
operations reachable from the migration graph (upgrade functions, not downgrade functions).
This is a source audit, not a live migration execution. Types/keys come from Base.metadata.
"""

import ast
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent


def migration_inventory(folder):
    revisions = {}
    for path in sorted(folder.glob("*.py")):
        tree = ast.parse(path.read_text())
        values = {
            node.targets[0].id: ast.literal_eval(node.value)
            for node in tree.body
            if isinstance(node, ast.Assign)
            and isinstance(node.targets[0], ast.Name)
            and node.targets[0].id in {"revision", "down_revision"}
        }
        revisions[values["revision"]] = values["down_revision"], tree
    seen, ordered = set(), []

    def parents(down):
        return () if down is None else (down,) if isinstance(down, str) else down

    def visit(revision):
        if revision in seen:
            return
        down, tree = revisions[revision]
        for parent in parents(down):
            visit(parent)
        seen.add(revision)
        ordered.append(tree)

    for revision in sorted(revisions):
        visit(revision)
    tables = set()
    for tree in ordered:
        # some migrations name the table through a module-level constant
        constants = {
            node.targets[0].id: node.value.value
            for node in tree.body
            if isinstance(node, ast.Assign)
            and isinstance(node.targets[0], ast.Name)
            and isinstance(node.value, ast.Constant)
        }

        def literal(arg):
            return constants[arg.id] if isinstance(arg, ast.Name) else ast.literal_eval(arg)

        upgrade = next(
            node
            for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name == "upgrade"
        )
        for node in ast.walk(upgrade):
            if not isinstance(node, ast.Call) or not isinstance(
                node.func, ast.Attribute
            ):
                continue
            action = node.func.attr
            if action not in {"create_table", "drop_table", "rename_table"}:
                continue
            name = literal(node.args[0])
            if action == "create_table":
                tables.add(name)
            else:
                tables.remove(name)
                if action == "rename_table":
                    tables.add(literal(node.args[1]))
    ancestors = {parent for down, _ in revisions.values() for parent in parents(down)}
    return tables, sorted(set(revisions) - ancestors)


def main():
    product = Path(sys.argv[1]).resolve()
    sys.path.insert(0, str(product / "services/management/src"))
    from sqlalchemy import UniqueConstraint
    from sqlalchemy.dialects.postgresql import dialect
    from management.db import models_registry  # noqa: F401
    from management.db.base import Base

    migrated, heads = migration_inventory(
        product / "services/management/alembic/versions"
    )
    actual = set(Base.metadata.tables)
    if migrated != actual:
        raise SystemExit(
            f"Migration/model table mismatch: migrations only {migrated - actual}; models only {actual - migrated}"
        )
    columns, keys = [], []
    for name, table in sorted(Base.metadata.tables.items()):
        for column in table.columns:
            sql_type = str(column.type.compile(dialect=dialect())).lower()
            columns.append(
                f"{name}|{column.name}|{sql_type}|{'YES' if column.nullable else 'NO'}"
            )
            if column.primary_key:
                keys.append(
                    f"{name}|{column.name}|PRIMARY KEY||||{table.primary_key.name or ''}"
                )
            for fk in sorted(column.foreign_keys, key=lambda fk: fk.target_fullname):
                keys.append(
                    f"{name}|{column.name}|FOREIGN KEY|{fk.column.table.name}|{fk.column.name}|{fk.ondelete or 'NO ACTION'}|{fk.constraint.name or ''}"
                )
        unique = [
            (
                constraint.name or "+".join(c.name for c in constraint.columns),
                list(constraint.columns),
            )
            for constraint in table.constraints
            if isinstance(constraint, UniqueConstraint)
        ]
        unique += [
            (index.name, list(index.columns)) for index in table.indexes if index.unique
        ]
        for label, members in sorted(unique, key=lambda item: item[0]):
            for column in members:
                keys.append(f"{name}|{column.name}|UNIQUE||||{label}")
    (HERE / "db-columns.txt").write_text("\n".join(columns) + "\n")
    (HERE / "db-keys.txt").write_text("\n".join(keys) + "\n")
    print(
        f"{len(actual)} tables, {len(columns)} columns, {sum(len(t.foreign_keys) for t in Base.metadata.tables.values())} foreign keys; migration heads: {', '.join(heads)}"
    )


if __name__ == "__main__":
    main()
