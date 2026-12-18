"""Physical database diagram (.drawio) from the current model schema snapshot.

usage: build_db_diagram.py cols.txt keys.txt out.drawio [module]
module: a key of db_groups.GROUPS; draws only that module's tables, and each table it references in
another module as a grey table with its key row only.
cols.txt: table|column|type|nullable
keys.txt: table|column|PRIMARY KEY, FOREIGN KEY or UNIQUE|ref_table|ref_column|on_delete|constraint

Tables sit in columns by business area. Lines run on a 10 px grid from the FK row to the referenced
table, never through a table and never along a segment another line already uses (A* router, as in
diagrams/03-conceptual-erd/build_erd.py).
"""
import heapq
import sys
from collections import defaultdict
from html import escape

cols, keys, out = sys.argv[1:4]
tables = defaultdict(list)
nullable = {}
for line in open(cols):
    t, c, ty, nul = line.rstrip('\n').split('|')
    tables[t].append((c, ty))
    nullable[(t, c)] = nul == 'YES'
pk, fk, uk, edges = set(), set(), set(), []
references = {}
for line in open(keys):
    fields = line.rstrip('\n').split('|')
    t, c, kind, ref = fields[:4]
    if kind == 'PRIMARY KEY':
        pk.add((t, c))
    elif kind == 'UNIQUE':
        uk.add((t, c))
    elif kind == 'FOREIGN KEY' and (t, c, ref) not in edges:
        fk.add((t, c))
        edges.append((t, c, ref))
        references[(t, c, ref)] = fields[4:]

MODULE = sys.argv[4] if len(sys.argv) > 4 else None
stubs = set()
if MODULE:
    from db_groups import GROUPS, FIGURES
    modules = FIGURES[MODULE][1] if MODULE in FIGURES else [MODULE]
    own = [t for m in modules for t in GROUPS[m] if t in tables]
    edges = [e for e in edges if e[0] in own]
    # a module figure shows only tables that take part in a drawn relationship
    own = [t for t in own if any(t in (s, r) for s, _, r in edges)]
    if not own:
        sys.exit(f'{MODULE}: no relationships to draw')
    stubs = {r for _, _, r in edges if r not in own}
    tables = defaultdict(list, {t: tables[t] for t in own + sorted(stubs)})

# columns of the layout, by business area, top to bottom
LAYOUT = [  # one business area per column
    ['tenants', 'tenant_memberships', 'user_platform_roles', 'auth_sessions', 'email_otps',
     'google_connection_grants', 'audit_events', 'audit_chain_heads', 'audit_checkpoints', 'incidents',
     'legal_holds', 'pending_purges'],
    ['projects', 'project_memberships', 'notification_preferences', 'spending_alerts', 'project_files',
     'document_classifications', 'project_records', 'datasets', 'dataset_versions', 'dataset_version_resources', 'dataset_classifications', 'data_use_grants',
     'dataset_column_classifications', 'data_connections', 'runners', 'runner_jobs', 'cloud_worker_seen'],
    ['users', 'research_contexts', 'research_runs', 'comments', 'notifications', 'notification_emails',
     'cost_entries', 'cost_ledger_start', 'budget_accounts', 'budget_allocations', 'budget_holds',
     'project_explore_sessions', 'project_explore_steps'],
    ['stage_runs', 'stage_decisions', 'run_gates', 'run_events', 'run_artifacts', 'research_seals',
     'research_envelope_entries', 'research_envelope_unseals', 'pi_consultations', 'pi_notes'],
    ['config_versions', 'config_snapshots', 'approval_policies', 'approval_requests', 'approval_votes',
     'authority_receipts', 'model_profiles', 'credential_versions', 'integration_secrets', 'model_leases',
     'engine_commands', 'release_manifests', 'share_grants'],
    ['exploration_notes', 'conflict_declarations', 'review_assignments', 'text_translations', 'domain_events',
     'domain_event_cursors', 'monitoring_events', 'monitoring_alerts', 'monitoring_capture_gaps',
     'monitoring_worker_states', 'paper_profiles', 'paper_index', 'paper_evidence'],
    ['workspaces', 'workspace_inputs', 'workspace_exploration_threads', 'workspace_exploration_steps', 'study_records', 'agent_sessions', 'agent_memory_sessions',
     'agent_memory_items', 'skills', 'skill_versions', 'workspace_skill_pins', 'skill_version_phases',
     'writing_document_versions', 'writing_bank_journals', 'writing_bank_contexts'],
]
# an edition of the report may drop tables (the one without the Local Node has no runners); a layout entry
# with no table is skipped, while a table with no layout entry is an error
if MODULE:  # module tables in up to three balanced columns, referenced tables in the last column
    n = max(1, min(3, (len(own) + 3) // 4))
    # tables that refer to other modules go last, top first, so they sit next to the grey stub column
    refs_out = {t: sum(1 for s, _, r in edges if s == t and r in stubs) for t in own}
    order = [t for t in own if not refs_out[t]] + sorted((t for t in own if refs_out[t]), key=lambda t: -refs_out[t])
    size = -(-len(order) // n)
    cols = [order[k * size:(k + 1) * size] for k in range(n)]
    cols[-1] = sorted(cols[-1], key=lambda t: -refs_out[t])
    # referenced tables are shown in full, so they fill as many columns as the module columns' height needs
    rows = lambda c: sum(len(tables[t]) + 6 for t in c)
    limit = max(rows(c) for c in cols if c)
    stub_cols = [[]]
    for t in sorted(stubs, key=lambda t: -sum(1 for _, _, r in edges if r == t)):
        if stub_cols[-1] and rows(stub_cols[-1]) + len(tables[t]) + 6 > limit:
            stub_cols.append([])
        stub_cols[-1].append(t)
    LAYOUT = [c for c in cols if c] + [c for c in stub_cols if c]
unplaced = set(tables) - {t for c in LAYOUT for t in c}
if unplaced:
    sys.exit(f'tables missing from the layout: {sorted(unplaced)}')
LAYOUT = [[t for t in c if t in tables] for c in LAYOUT]

# Report naming: tables are PascalCase plurals (ResearchRuns), columns PascalCase (CreatedAt), a surrogate key
# "id" is shown as the singular table name plus ID (ResearchRunID). The snapshot keeps the database names.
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


def column_label(t, c):
    return singular(t) + 'ID' if c == 'id' else pascal(c)


# HEAD + ROW / 2 is a multiple of G, so every row centre lies on the routing grid
G, W, ROW, HEAD, GAPX, GAPY, M = 10, 300, 20, 30, 400, 160, 60
TOP = 400  # free lanes above the tables
# heavily referenced tables are wider, so every incoming line gets its own point on the top or bottom side
WIDE = {'users': 1000, 'projects': 420, 'research_runs': 560, 'stage_runs': 420}
if MODULE:  # each incoming line needs its own point on the top or bottom side
    incoming = defaultdict(int)
    for _, _, r in edges:
        incoming[r] += 1
    WIDE = {t: max(W, (incoming[t] * 2 + 2) * G // 2 * 2) for t in tables}
    GAPX, TOP = 240, 240
    HEAD, ROW = 35, 30  # dbdiagram-like rows; HEAD + ROW / 2 stays on the routing grid
# Preserve the table grammar while giving long names/types their actual text width.
NAME_WIDTH = {t: max(150, max(len(column_label(t, c)) for c, _ in rows) * 7 + 12) for t, rows in tables.items()}
TYPE_WIDTH = {t: max(120, max(len(ty) for _, ty in rows) * (8 if MODULE else 6) + (70 if MODULE else 30)) for t, rows in tables.items()}
WIDE = {t: max(WIDE.get(t, W), ((64 + NAME_WIDTH[t] + TYPE_WIDTH[t] + G - 1) // G) * G)
        for t in tables}
boxes, x = {}, M
for column in LAYOUT:
    y, cw = TOP, max(WIDE.get(t, W) for t in column)
    for t in column:
        h = HEAD + ROW * len(tables[t])
        boxes[t] = (x, y, WIDE.get(t, W), h)
        y += (h + GAPY + G - 1) // G * G  # keep table tops on the grid
    x += cw + GAPX
MAXX = x + M
MAXY = max(y + h for _, y, _, h in boxes.values()) + 400  # free lanes below the tables


blocked = set()
for x, y, w, h in boxes.values():
    for gx in range(x - G, x + w + G + 1, G):
        for gy in range(y - G, y + h + G + 1, G):
            blocked.add((gx, gy))
used, taken, reserved = {}, set(), set()
STEP = {'E': (G, 0, 'h'), 'W': (-G, 0, 'h'), 'S': (0, G, 'v'), 'N': (0, -G, 'v')}
OPP = {'E': 'W', 'W': 'E', 'N': 'S', 'S': 'N'}


def src_ports(t, c):
    """Both ends of the FK row, two grid cells outside the table."""
    x, y, w, h = boxes[t]
    ry = y + HEAD + ROW // 2 + [k for k, _ in tables[t]].index(c) * ROW
    out = [((x - 2 * G, ry), (0, (ry - y) / h), 'W'), ((x + w + 2 * G, ry), (1, (ry - y) / h), 'E')]
    return [p for p in out if p[0] not in taken and not used.get(p[0])]


def dst_ports(t):
    """Grid points along the top and bottom sides of the referenced table, so a line never seems to point at a column."""
    x, y, w, h = boxes[t]
    out = []
    for gx in range(x + G, x + w - G + 1, G):
        out.append(((gx, y - 2 * G), ((gx - x) / w, 0), 'N'))
        out.append(((gx, y + h + 2 * G), ((gx - x) / w, 1), 'S'))
    return [p for p in out if p[0] not in taken and not used.get(p[0]) and p[0] not in reserved]


def route(t, c, r):
    starts, goals = src_ports(t, c), {p[0]: p for p in dst_ports(r)}
    own = {p[0] for p in starts}
    tx, ty, tw, th = boxes[r]

    def hdist(p):
        return (max(tx - p[0], 0, p[0] - tx - tw) + max(ty - p[1], 0, p[1] - ty - th)) / G

    heap, best, prev = [], {}, {}
    for pt, rel, d in starts:
        best[(pt, d)] = 0
        prev[(pt, d)] = None
        heapq.heappush(heap, (hdist(pt), 0, (pt, d), rel))
    while heap:
        _, cost, st, rel0 = heapq.heappop(heap)
        if cost > best.get(st, 1e18):
            continue
        pt, d = st
        # arrive moving into the side of the goal port (opposite of its outward direction)
        if pt in goals and prev[st] is not None and d == OPP[goals[pt][2]]:
            path = [st]
            while prev[path[-1]] is not None:
                path.append(prev[path[-1]])
            return [p for p, _ in reversed(path)], rel0, goals[pt][1]
        for nd, (dx, dy, ax) in STEP.items():
            if nd == OPP[d]:
                continue
            q = (pt[0] + dx, pt[1] + dy)
            if not (0 <= q[0] <= MAXX and 0 <= q[1] <= MAXY) or (q in blocked and q not in goals):
                continue
            if q in taken or (q in reserved and q not in own):
                continue
            overlap = ax in used.get(pt, ()) or ax in used.get(q, ())
            if overlap:
                continue
            nc = cost + 1 + (4 if nd != d else 0) + (12 if used.get(q) else 0) + (60 if overlap else 0)
            ns = (q, nd)
            if nc < best.get(ns, 1e18):
                best[ns] = nc
                prev[ns] = st
                heapq.heappush(heap, (nc + hdist(q), nc, ns, rel0))
    sys.exit(f'no route {t}.{c} -> {r}')


def take(path):
    for a, b in zip(path, path[1:]):
        ax = 'h' if a[1] == b[1] else 'v'
        used.setdefault(a, set()).add(ax)
        used.setdefault(b, set()).add(ax)
    taken.update((path[0], path[-1]))


SHORT = {'character varying': 'varchar', 'timestamp with time zone': 'timestamptz',
         'timestamp without time zone': 'timestamp', 'double precision': 'float8'}
cells = []
for t, (x, y, w, h) in boxes.items() if MODULE else ():
    head = '#9e9e9e' if t in stubs else '#3d6594'
    cells.append(f'<mxCell id="t_{t}" value="{pascal(t)}" style="shape=table;startSize={HEAD};container=1;collapsible=0;'
                 f'childLayout=tableLayout;fontStyle=1;align=left;spacingLeft=10;fillColor={head};fontColor=#ffffff;'
                 f'strokeColor={head};swimlaneFillColor=#f5f5f5;columnLines=0;rowLines=1;fontSize=14;shadow=1;" vertex="1" parent="1">'
                 f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
    for n, (c, ty) in enumerate(tables[t]):
        is_pk, is_fk = (t, c) in pk, (t, c) in fk
        name = escape(column_label(t, c)) + (' &#128273;' if is_pk else ' &#128279;' if is_fk else '')
        ty = escape(SHORT.get(ty, ty)) + ('' if nullable[(t, c)] or is_pk else
                                          ' <span style="background-color:#e8e8e8;color:#9a9a9a;">&nbsp;NN&nbsp;</span>')
        rid = f'r_{t}_{c}'
        cells.append(f'<mxCell id="{rid}" value="" style="shape=tableRow;horizontal=0;startSize=0;fillColor=none;'
                     f'collapsible=0;dropTarget=0;top=0;left=0;right=0;bottom=0;" vertex="1" parent="t_{t}">'
                     f'<mxGeometry y="{HEAD + n * ROW}" width="{w}" height="{ROW}" as="geometry"/></mxCell>')
        for k, (val, cx, cw, al) in enumerate(((name, 0, w - TYPE_WIDTH[t], 'left'),
                                               (ty, w - TYPE_WIDTH[t], TYPE_WIDTH[t], 'right'))):
            font = 'fontStyle=1;' if is_pk and k == 0 else ''
            fam = 'fontFamily=Courier New;fontColor=#555555;' if k else 'fontColor=#333333;'
            cells.append(f'<mxCell id="{rid}_{k}" value="{escape(val)}" style="shape=partialRectangle;connectable=0;fillColor=none;'
                         f'top=0;left=0;bottom=0;right=0;html=1;align={al};spacingLeft=10;spacingRight=10;fontSize=12;{font}{fam}" '
                         f'vertex="1" parent="{rid}"><mxGeometry x="{cx}" width="{cw}" height="{ROW}" as="geometry">'
                         f'<mxRectangle width="{cw}" height="{ROW}" as="alternateBounds"/></mxGeometry></mxCell>')
for t, (x, y, w, h) in () if MODULE else boxes.items():
    cells.append(f'<mxCell id="t_{t}" value="{pascal(t)}" style="shape=table;startSize={HEAD};container=1;collapsible=0;'
                 f'childLayout=tableLayout;fontStyle=1;align=center;fillColor={'#f5f5f5' if t in stubs else '#dae8fc'};strokeColor={'#999999' if t in stubs else '#6c8ebf'};fontSize=13;" '
                 f'vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
    for n, (c, ty) in enumerate(tables[t]):
        tag = '/'.join(label for label, members in [('PK', pk), ('FK', fk), ('UK', uk)] if (t, c) in members)
        ty = SHORT.get(ty, ty) + ('' if nullable[(t, c)] else ' NN')
        style = 'fontStyle=1;' if tag == 'PK' else 'fontStyle=2;' if tag == 'FK' else ''
        rid = f'r_{t}_{c}'
        cells.append(f'<mxCell id="{rid}" value="" style="shape=tableRow;horizontal=0;startSize=0;fillColor=none;'
                     f'collapsible=0;dropTarget=0;top=0;left=0;right=0;bottom=0;" vertex="1" parent="t_{t}">'
                     f'<mxGeometry y="{HEAD + n * ROW}" width="{w}" height="{ROW}" as="geometry"/></mxCell>')
        for k, (val, cx, cw) in enumerate(((tag, 0, 64), (escape(column_label(t, c)), 64, NAME_WIDTH[t]),
                                         (escape(ty), 64 + NAME_WIDTH[t], w - 64 - NAME_WIDTH[t]))):
            cells.append(f'<mxCell id="{rid}_{k}" value="{val}" style="shape=partialRectangle;connectable=0;fillColor=none;'
                         f'top=0;left=0;bottom=0;right=0;align=left;spacingLeft=4;fontSize=11;{style}" vertex="1" '
                         f'parent="{rid}"><mxGeometry x="{cx}" width="{cw}" height="{ROW}" as="geometry">'
                         f'<mxRectangle width="{cw}" height="{ROW}" as="alternateBounds"/></mxGeometry></mxCell>')


def span(e):
    a, b = boxes[e[0]], boxes[e[2]]
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


reserved = {p[0] for t, c, _ in edges for p in src_ports(t, c)}
# FK rows' ports are kept free, so destination ports never sit on them
# short links first, so they get the direct lanes; each FK row exits on its own grid point
for n, (t, c, r) in enumerate(sorted(edges, key=span)):
    path, (ex, ey), (nx, ny) = route(t, c, r)
    take(path)
    bends = [p for i, p in enumerate(path) if i in (0, len(path) - 1)
             or (path[i - 1][0] == p[0]) != (p[0] == path[i + 1][0])]
    one = 'ERzeroToOne' if nullable[(t, c)] else 'ERmandOne'
    ref_column, on_delete, *_ = references[(t, c, r)] or ['id', 'NO ACTION']
    description = escape(f'{pascal(t)}.{column_label(t, c)} -> {pascal(r)}.{column_label(r, ref_column)}; ON DELETE {on_delete}')
    cells.append(f'<mxCell id="e{n}" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;'
                 f'exitX={ex:.4f};exitY={ey:.4f};exitDx=0;exitDy=0;entryX={nx:.4f};entryY={ny:.4f};entryDx=0;entryDy=0;'
                 f'startArrow=ERmany;endArrow={one};startFill=0;endFill=0;strokeColor=#555555;" edge="1" parent="1" '
                 f'source="t_{t}" target="t_{r}" tooltip="{description}"><mxGeometry relative="1" as="geometry"><Array as="points">'
                 + ''.join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in bends) + '</Array></mxGeometry></mxCell>')
xml = ('<mxfile><diagram name="Database Diagram"><mxGraphModel grid="1" gridSize="10"><root><mxCell id="0"/>'
       '<mxCell id="1" parent="0"/>' + ''.join(cells) + '</root></mxGraphModel></diagram></mxfile>')
open(out, 'w').write(xml)
print(len(tables), 'tables', len(edges), 'foreign keys')
