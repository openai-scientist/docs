"""DBML for the online ERD (dbdiagram.io) from the same schema snapshot as the report figures.

usage: build_dbml.py cols.txt keys.txt out.dbml [module]
Without a module: every table, with one TableGroup per data module (Report 7 sections IV 2.2.1 to 2.2.12).
With a module: the tables of that module, plus each table it references in another module (key row only),
the same content as that module's figure in the report.
Names follow the figures: PascalCase tables, the surrogate key as singular table name plus ID.
"""
import sys
from collections import defaultdict
from db_groups import GROUPS, TITLES, FIGURES

cols, keys, out = sys.argv[1:4]
module = sys.argv[4] if len(sys.argv) > 4 else None
SHORT = {'character varying': 'varchar', 'timestamp with time zone': 'timestamptz',
         'timestamp without time zone': 'timestamp', 'double precision': 'float8'}
ACRONYM = {'id': 'ID', 'pi': 'PI', 'otp': 'OTP', 'otps': 'OTPs', 'sha256': 'SHA256', 'url': 'URL'}


def pascal(name):
    return ''.join(ACRONYM.get(p, p.capitalize()) for p in name.split('_'))


def singular(table):
    *head, last = table.split('_')
    if last.endswith('ies'):
        last = last[:-3] + 'y'
    elif last.endswith(('sses', 'ches', 'shes', 'xes')):
        last = last[:-2]
    elif last.endswith('s') and not last.endswith('ss'):
        last = last[:-1]
    return pascal('_'.join(head + [last]))


def label(t, c):
    return singular(t) + 'ID' if c == 'id' else pascal(c)


tables, nullable = defaultdict(list), {}
for line in open(cols):
    t, c, ty, nul = line.rstrip('\n').split('|')
    tables[t].append((c, ty))
    nullable[(t, c)] = nul == 'YES'
pk, uk, refs = set(), set(), []
for line in open(keys):
    t, c, kind, ref, refcol = (line.rstrip('\n').split('|') + [''] * 5)[:5]
    if kind == 'PRIMARY KEY':
        pk.add((t, c))
    elif kind == 'UNIQUE':
        uk.add((t, c))
    elif kind == 'FOREIGN KEY' and (t, c, ref, refcol or 'id') not in refs:
        refs.append((t, c, ref, refcol or 'id'))

if module:
    modules = FIGURES[module][1] if module in FIGURES else [module]
    own = [t for m in modules for t in GROUPS[m] if t in tables]
    refs = [r for r in refs if r[0] in own]
    # same content as the report figure: only related tables, referenced tables in full
    show = {t: tables[t] for t in sorted({r[0] for r in refs} | {r[2] for r in refs})}
else:
    show = dict(tables)

lines = []
for t in sorted(show):
    lines.append(f'Table {pascal(t)} {{')
    for c, ty in show[t]:
        attrs = [a for a, on in (('pk', (t, c) in pk), ('unique', (t, c) in uk and (t, c) not in pk),
                                 ('not null', not nullable[(t, c)] and (t, c) not in pk)) if on]
        ty = SHORT.get(ty.split('(')[0], ty.split('(')[0]) + ty[len(ty.split('(')[0]):]
        lines.append(f'  {label(t, c)} "{ty}"' + (f' [{", ".join(attrs)}]' if attrs else ''))
    lines.append('}\n')
for t, c, r, rc in refs:
    if t in show and r in show:
        lines.append(f'Ref: {pascal(t)}.{label(t, c)} > {pascal(r)}.{label(r, rc)}')
if not module:
    for key, members in GROUPS.items():
        names = ' '.join(pascal(t) for t in members if t in tables)
        lines.append(f'\nTableGroup {key.replace("-", "_")} [note: "{TITLES[key]}"] {{\n  ' + '\n  '.join(names.split()) + '\n}')
open(out, 'w').write('\n'.join(lines) + '\n')
print(len(show), 'tables', sum(1 for l in lines if l.startswith('Ref')), 'refs')
