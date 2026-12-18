"""Fill the school template "Report5_Unit Test" (xlsx copy of the .xls) from the specs and pytest JUnit XML.

usage: build_unit_test.py TEMPLATE.xlsx LOGOS_ROOT JUNIT_DIR VERSION OUT.xlsx

TEMPLATE  the school workbook converted to xlsx; sheet "Function 1" is the style source of every function sheet.
LOGOS_ROOT  the logos repository at VERSION. Each UTCID reads its own test function there, so the Condition and
          Confirm rows show the caller role, the HTTP answers, the error codes and the exceptions it asserts.
JUNIT_DIR  one JUnit XML per package of the same run (<package>.xml); it gives the result of every UTCID, and
          all of them together give the whole-suite figures in the Notes.
Functions: the back end (unit_spec.py, management service) and the four Workspaces (workspace_spec.py).
The Research Run and the five AI stages of the earlier system are no longer part of the product and are left out.
"""
import ast
from test_owner import owner
import glob
import os
import re
import sys
import xml.etree.ElementTree as ET
from copy import copy
from datetime import datetime

import openpyxl
from openpyxl.styles import Alignment, Font
from openpyxl.worksheet.hyperlink import Hyperlink
from openpyxl.utils import get_column_letter


def link(cell, sheet):
    """Internal link to another sheet, styled like the FI2M sample: blue and underlined."""
    cell.hyperlink = Hyperlink(ref=cell.coordinate, location=f"'{sheet}'!A1")
    cell.font = Font(name=cell.font.name, size=cell.font.sz, bold=cell.font.b, color='FF0000FF', underline='single')


def plain(cell):
    """Ordinary list text, as in the sample: black, no underline."""
    cell.font = Font(name=cell.font.name, size=cell.font.sz, bold=cell.font.b, italic=cell.font.i)

from workspace_spec import WORKSPACE_FUNCTIONS
from unit_spec import FUNCTIONS as BACKEND

tpl, logos_root, junit_dir, version, out = sys.argv[1:6]
PROJECT = 'Design and Evaluation of an AI Data Agent for Automated Data Analysis Using User-Provided Datasets'
CODE, CREATOR = 'FA26SE115', 'Ngô Thành Đạt'
REVIEWER = 'Lê Vũ Phương Hòa'
# functions of the earlier Research Run system, kept in the code but no longer part of the product
RETIRED = {'create_run', 'stream_run_events', 'answer_stage_gate', 'accept', 'amend_case', 'stop_run', 'overview', 'events',
           'export_run', 'unseal_envelope', 'submit', 'allocate', 'create_runner'}


def kind_of(test):
    """N/A/B of a test from its name, for the AI engine sheets that have no hand-set type."""
    t = test.lower()
    if re.search(r'refus|reject|cannot|can_not|_not_|_no_|never|fail|invalid|wrong|unknown|missing|error|block|forbid|stale|without', t):
        return 'A'
    if re.search(r'limit|cap\b|_max|_min|empty|zero|once|boundary|budget|first|last|edge|exact|only_|at_most|at_least|single', t):
        return 'B'
    return 'N'


# tests behind these markers are deselected by the run command, so they have no result
SKIP_MARKS = ('mark.bench', 'mark.slow', 'mark.live')


def runs(n):
    return n.name.startswith('test_') and not any(m in ast.unparse(d) for d in n.decorator_list for m in SKIP_MARKS)


def test_functions(path):
    tree = ast.parse(open(path).read())
    fn = (ast.FunctionDef, ast.AsyncFunctionDef)
    return [n.name for n in tree.body if isinstance(n, fn) and runs(n)] + \
           [m.name for c in tree.body if isinstance(c, ast.ClassDef) for m in c.body if isinstance(m, fn) and runs(m)]


FUNCTIONS = []
for f in BACKEND:
    if f['local_node'] or f['code'] in RETIRED:
        continue
    FUNCTIONS.append(f | dict(pkg='management', dir='services/management', side='Back end',
                              cases=[(m, t, k) for m, t, k, *_ in f['cases']]))


def length(path, name):
    tree = ast.parse(open(path).read())
    for n in ast.walk(tree):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == name:
            return n.end_lineno - n.lineno + 1
    sys.exit(f'no function {name} in {path}')


for f in WORKSPACE_FUNCTIONS:
    module = f['file'][:-3].replace('/', '.').removeprefix('tests.')
    tests = test_functions(os.path.join(logos_root, f['dir'], f['file']))
    FUNCTIONS.append(f | dict(side='Workspace', loc=length(os.path.join(logos_root, f['dir'], f['cls']), f['code']),
                              cases=[(module, t, kind_of(t)) for t in tests]))

# ---- results of the real run, by (package, classname, test); a parametrised test passes only if all its cases pass
res, when, suite = {}, None, {}
for path in sorted(glob.glob(os.path.join(junit_dir, '*.xml'))):
    root = ET.parse(path).getroot()
    pkg = os.path.basename(path)[:-4]
    n = dict(tests=0, failures=0, errors=0, skipped=0)
    for s in root.iter('testsuite'):
        for k in n:
            n[k] += int(s.get(k, 0))
        if pkg == 'management':
            when = when or datetime.fromisoformat(s.get('timestamp')).replace(tzinfo=None)
    suite[pkg] = n
    for tc in root.iter('testcase'):
        key = (pkg, tc.get('classname'), re.sub(r'\[.*', '', tc.get('name')))
        o = 'F' if tc.find('failure') is not None or tc.find('error') is not None else 'U' if tc.find('skipped') is not None else 'P'
        res[key] = o if res.get(key, 'P') == 'P' else res[key]


def result(pkg, module, test):
    hits = [o for (p, c, t), o in res.items() if p == pkg and (c.endswith(module) or c.endswith(module.rsplit('.', 1)[-1])) and t == test]
    if not hits:
        sys.exit(f'no result for {pkg} {module}::{test}')
    return 'F' if 'F' in hits else 'U' if 'U' in hits else 'P'


# ---- facts each test asserts, read from its source
_trees = {}
ROLES = [('Platform Admin', r'platform_admin|\badmin\b|operator'), ('Project Manager', r'\bpm\b|manager|owner'),
         ('Researcher', r'researcher'), ('Reviewer', r'reviewer'), ('Outsider (not a member)', r'outsider|stranger|non_member|other_user'),
         ('Not signed in', r'anonymous|no_session|without_session|signed_out|unauth')]
STATUS = {200: 'OK', 201: 'Created', 202: 'Accepted', 204: 'No Content', 302: 'Found (redirect)', 303: 'See Other (redirect)',
          400: 'Bad Request', 401: 'Unauthorized', 403: 'Forbidden', 404: 'Not Found', 409: 'Conflict', 410: 'Gone',
          412: 'Precondition Failed', 413: 'Payload Too Large', 415: 'Unsupported Media Type', 422: 'Unprocessable Entity',
          423: 'Locked', 428: 'Precondition Required', 429: 'Too Many Requests', 502: 'Bad Gateway', 503: 'Service Unavailable'}


def test_path(folder, module):
    tests_dir = os.path.join(logos_root, folder, 'tests')
    hits = [p for p in glob.glob(os.path.join(tests_dir, '**', 'test_*.py'), recursive=True)
            if p.endswith('/' + module.replace('.', '/').removeprefix('tests/') + '.py')]
    if not hits:
        sys.exit(f'no test file for {folder} {module}')
    return hits[0]


def test_source(folder, module, test):
    tests_dir = os.path.join(logos_root, folder, 'tests')
    hits = [p for p in glob.glob(os.path.join(tests_dir, '**', 'test_*.py'), recursive=True)
            if p.endswith('/' + module.replace('.', '/').removeprefix('tests/') + '.py')]
    if not hits:
        sys.exit(f'no test file for {folder} {module}')
    rel = os.path.relpath(hits[0], os.path.join(logos_root, folder)).replace(os.sep, '/')
    if hits[0] not in _trees:
        text = open(hits[0]).read()
        _trees[hits[0]] = (text, ast.parse(text))
    text, tree = _trees[hits[0]]
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == test:
            return f'{folder}/{rel}', ast.get_source_segment(text, node)
    sys.exit(f'no test {test} in {rel}')


def facts(f, module, test, kind):
    """Condition and Confirm values of one UTCID: (group, value) pairs taken from what the test does and asserts."""
    rel, src = test_source(f['dir'], module, test)
    body = src.lower()
    api = True  # every function of this edition is reached through the FastAPI test client
    if api:
        cond = [('Caller', name) for name, rx in ROLES if re.search(rx, body)] or [('Caller', 'Function called directly (no HTTP caller)')]
    else:  # the AI engine is called in process; say what stands in for the model and the data
        cond = [('Setup', v) for v, rx in (('Scripted AI model replies', r'reply\(|toolcall|scripted|script\('),
                                           ('Table data built in the test', r'dataframe|pd\.|table|rows'),
                                           ('Workspace of the stage', r'workspace|ws\b')) if re.search(rx, body)] \
            or [('Setup', 'Inputs built in the test')]
    scenario = test[5:].replace('_', ' ')
    cond.append(('Scenario (input)', scenario[0].upper() + scenario[1:]))
    codes = sorted({int(c) for c in re.findall(r'status_code\s*(?:==|in\s*\(?)\s*\(?\s*(\d{3})', src)}
                   | {int(c) for c in re.findall(r'_error\(\s*(\d{3})', src)})
    errors = sorted(set(re.findall(r'["\']([A-Z][A-Z0-9]+(?:_[A-Z0-9]+)+)["\']', src))) if api else []
    conf = [('Return', f'HTTP {c} {STATUS.get(c, "")}'.strip()) for c in codes if c < 400]
    conf += [('Exception', f'HTTP {c} {STATUS.get(c, "")}'.strip()) for c in codes if c >= 400]
    conf += [('Exception', f'Error code {e}') for e in errors]
    if re.search(r'pytest\.raises\((\w+)', src):
        conf += [('Exception', f'Raises {x}') for x in sorted(set(re.findall(r'pytest\.raises\((\w+)', src)))]
    if not any(g == 'Return' for g, _ in conf):
        if api:
            conf.append(('Return', 'Asserted values returned and stored' if kind != 'A' else 'Nothing is changed in the database'))
        elif kind == 'A':
            conf.append(('Return', 'Output refused or flagged; nothing is published'))
        else:
            conf.append(('Return', 'Output matches the asserted values'))
    if 'audit' in body:
        conf.append(('Log message', 'Audit entry written for the action'))
    if re.search(r'notifications?\b|outbox|sent_mail|mailbox', body):
        conf.append(('Log message', 'Notification or email queued'))
    return rel, cond, conf


# ---- workbook
wb = openpyxl.load_workbook(tpl)
proto = wb['Function 1']
for name in ('Function 2', 'Function3', 'Example'):
    del wb[name]
ST = {k: copy(proto[c]._style) for k, c in dict(head='A10', side='A11', nav='B9', pre='B10', grp='B14', val='D15',
                                                strip='E15', mark='F15', utc='F9', res='F39', label='B40', edge='E40',
                                                date='F41', blank='Z200').items()}


def put(ws, row, col, value, style):
    c = ws.cell(row=row, column=col, value=value)
    c._style = copy(ST[style])
    return c


def clear_from(ws, first):
    for rng in list(ws.merged_cells.ranges):
        if rng.min_row >= first:
            ws.unmerge_cells(str(rng))
    for row in ws.iter_rows(min_row=first, max_row=ws.max_row):
        for c in row:
            c.value = None
            c._style = copy(ST['blank'])


total = sum(len(f['cases']) for f in FUNCTIONS)
nb = sum(f['side'] == 'Back end' for f in FUNCTIONS)
ne = len(FUNCTIONS) - nb
whole = {k: sum(n[k] for n in suite.values()) for k in ('tests', 'failures', 'errors', 'skipped')}

# --- Cover
cv = wb['Cover']
cv['B4'], cv['F4'], cv['B5'], cv['F5'] = PROJECT, CREATOR, CODE, when.strftime('%m/%d/%Y')
cv['B6'], cv['F6'] = '=B5&"_"&"Unit Test"&"_"&F6', 'v1.1'
# Record of change: every earlier build of this workbook, read from the git history of deliverables/
rows = [
    ('10/30/2026', 'v0.1', 'Initial unit test document', 'A', 'Unit test cases for 40 management functions, pytest run on logos af201866', 'logos/services/management/tests'),
    ('11/27/2026', 'v0.2', 'Rebuild from current code', 'M', 'Unit test cases rebuilt for 40 management functions (local node excluded), pytest run on logos 9e65ea8a', 'logos/services/management/tests'),
    ('12/05/2026', 'v0.3', 'Rerun', 'M', 'Rerun after the test coverage work on logos cb52c1ce', 'Report 5 section 3'),
    ('12/06/2026', 'v1.0', 'AI engine added, final run', 'M', 'Back-end and AI engine functions on logos 295426c3', 'Report 3 (SRS), Report 4 (SDD)'),
    (when.strftime('%m/%d/%Y'), 'v1.1', 'Rebuilt for the Workspace system', 'M',
     f'Research Run and AI stage functions replaced by the four Workspaces: {nb} back-end and {ne} Workspace functions, '
     f'{total} UTCIDs on logos {version}', 'Report 7 chapter V'),
]
for i, row in enumerate(rows):
    for j, v in enumerate(row):
        c = cv.cell(row=11 + i, column=1 + j, value=v)
        c._style = copy(cv.cell(row=11, column=1 + j)._style)
        c.alignment = Alignment(wrap_text=True, vertical='top')
        c.number_format = '@'  # template E11 carries a [$-409] date format that viewers print as a '$'

# --- Functions list
fn = wb['Functions']
fn['E6'] = 100
fn['E7'] = (f'1. Operating System: macOS 15 (Apple Silicon).\n'
            f'2. Backend: Python 3.12, FastAPI, uv workspace "logos" at commit {version} (dev branch); pytest, one project after another.\n'
            '3. Back end and Workspaces (services/management): a fresh SQLite database per test through the test harness; PostgreSQL-only tests (marker db) are not run.\n'
            '4. Workspace agents use scripted AI model replies built in each test; no model provider is called.\n'
            '5. Command: uv run --package management pytest tests/unit tests/integration -m "not slow and not live and not bench" --junitxml=management.xml\n'
            '6. External services (AI model providers, email, object storage, Google, literature catalogues, external databases) are replaced by test doubles.\n'
            '7. No web browser: every function is called through the FastAPI test client.')
fn['E7'].alignment = Alignment(wrap_text=True, vertical='top')
fn_style = [copy(fn.cell(row=11, column=c)._style) for c in range(1, 9)]
for row in fn.iter_rows(min_row=11, max_row=fn.max_row):
    for c in row:
        c.value, c.hyperlink = None, None
for i, f in enumerate(FUNCTIONS, 1):
    r = 10 + i
    vals = [i, f"{f['side']}: {f['req']}", f['cls'], f['code'], f"{'BE' if f['side'] == 'Back end' else 'WS'}-{i:02d}", f['code'], f['desc'], f['pre']]
    for col, v in enumerate(vals, 1):
        c = fn.cell(row=r, column=col, value=v)
        c._style = copy(fn_style[col - 1])
        c.alignment = Alignment(wrap_text=True, vertical='top')
        plain(c)
    link(fn.cell(row=r, column=6), f['code'][:31])

DEFECTS = []
# --- one sheet per function
for i, f in enumerate(FUNCTIONS):
    ws = wb.copy_worksheet(proto)
    ws.title = f['code'][:31]
    clear_from(ws, 9)
    ws['C2'], ws['L2'] = f'=Functions!E{11 + i}', f'=Functions!D{11 + i}'
    # created by the members who wrote the function's tests; executed by the member who ran them
    authors = {owner(test_path(f['dir'], m), t) for m, t, _ in f['cases']}
    ws['C3'], ws['L3'], ws['C4'] = ', '.join(sorted(authors)), CREATOR, f['loc']
    ws['L4'] = '=IF(Functions!E6<>"N/A",MAX(0,ROUNDUP(C4*Functions!E6/1000,0)-O7),"N/A")'
    cases = []
    for module, test, kind in f['cases']:
        rel, cond, conf = facts(f, module, test, kind)
        cases.append(dict(module=module, test=test, kind=kind, rel=rel, cond=cond, conf=conf))
    ws['C5'] = f"{f['desc']} Test file(s): " + ', '.join(dict.fromkeys(c['rel'] for c in cases))
    ws['C5'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.row_dimensions[5].height = 30
    n = len(cases)
    first, last = get_column_letter(6), get_column_letter(5 + n)
    for j in range(n):
        put(ws, 9, 6 + j, f'UTCID{j + 1:02d}', 'utc')
    for col in range(1, 6):
        put(ws, 9, col, None, 'nav')
    row = 10

    def value_row(text, marks):
        global row
        c = put(ws, row, 2, text, 'val')
        c.alignment = Alignment(horizontal='right', vertical='center', wrap_text=True)
        ws.merge_cells(start_row=row, start_column=2, end_row=row, end_column=4)
        put(ws, row, 5, None, 'strip')
        ws.row_dimensions[row].height = 13 * max(1, -(-len(text) // 38))
        for j in range(n):
            put(ws, row, 6 + j, 'O' if j in marks else None, 'mark')
        row += 1

    def block(key):
        global row
        groups = {}
        for j, case in enumerate(cases):
            for g, v in case[key]:
                groups.setdefault(g, {}).setdefault(v, set()).add(j)
        for g, values in groups.items():
            put(ws, row, 2, g, 'grp')
            row += 1
            for v, cols in values.items():
                value_row(v, cols)

    put(ws, row, 2, 'Precondition', 'pre')
    row += 1
    value_row(f['pre'], set(range(n)))
    block('cond')
    confirm_row = row
    block('conf')
    for r in range(10, row):
        put(ws, r, 1, None, 'side')
    put(ws, 10, 1, 'Condition', 'head')
    put(ws, confirm_row, 1, 'Confirm', 'head')
    for r in range(row, row + 5):
        put(ws, r, 1, None, 'side')
        put(ws, r, 5, None, 'edge')
    put(ws, row, 1, 'Result', 'head')
    put(ws, row, 2, 'Type(N : Normal, A : Abnormal, B : Boundary)', 'label')
    ws.merge_cells(start_row=row, start_column=2, end_row=row, end_column=4)
    trow = row
    for j, c in enumerate(cases):
        put(ws, row, 6 + j, c['kind'], 'res')
    row += 1
    put(ws, row, 2, 'Passed/Failed', 'label')
    ws.merge_cells(start_row=row, start_column=2, end_row=row, end_column=4)
    prow = row
    for j, c in enumerate(cases):
        put(ws, row, 6 + j, result(f['pkg'], c['module'], c['test']), 'res')
    row += 1
    put(ws, row, 2, 'Executed Date', 'label')
    ws.merge_cells(start_row=row, start_column=2, end_row=row, end_column=4)
    for j in range(n):
        c = put(ws, row, 6 + j, when.strftime('%m/%d/%Y'), 'date')
        c.number_format = 'mm/dd/yyyy'
        c.alignment = Alignment(textRotation=90, horizontal='center')
    ws.row_dimensions[row].height = 58
    row += 1
    put(ws, row, 2, 'Defect ID', 'label')
    ws.merge_cells(start_row=row, start_column=2, end_row=row, end_column=4)
    for j, c in enumerate(cases):  # every failed UTCID gets the next defect id of the workbook
        if result(f['pkg'], c['module'], c['test']) == 'F':
            DEFECTS.append(f"{f['code']} / {c['test']}")
            cell = put(ws, row, 6 + j, f'DFID{len(DEFECTS):03d}', 'res')
            cell.alignment = Alignment(textRotation=90, horizontal='center')
    ws.row_dimensions[row].height = 50
    row += 1
    put(ws, row, 2, 'Test function (pytest)', 'label')
    ws.merge_cells(start_row=row, start_column=2, end_row=row, end_column=4)
    for j, c in enumerate(cases):
        cell = put(ws, row, 6 + j, c['test'], 'res')
        cell.alignment = Alignment(textRotation=90, vertical='bottom', horizontal='center')
    ws.row_dimensions[row].height = min(409, 12 + 5.6 * max(len(c['test']) for c in cases))
    ws['A7'] = f'=COUNTIF({first}{prow}:{last}{prow},"P")'
    ws['C7'] = f'=COUNTIF({first}{prow}:{last}{prow},"F")'
    ws['F7'] = '=SUM(O7,-A7,-C7)'
    ws['L7'] = f'=COUNTIF({first}{trow}:{last}{trow},"N")'
    ws['M7'] = f'=COUNTIF({first}{trow}:{last}{trow},"A")'
    ws['N7'] = f'=COUNTIF({first}{trow}:{last}{trow},"B")'
    ws['O7'] = f'=COUNTA({first}9:{last}9)'
    for k in range(n):
        ws.column_dimensions[get_column_letter(6 + k)].width = 4.5

# --- Statistics
sx = wb['Statistics']
sx['F4'], sx['F5'], sx['F6'] = CREATOR, REVIEWER, when.strftime('%m/%d/%Y')
sx['F6'].number_format = 'mm/dd/yyyy'
sx['B6'] = '=B5&"_"&"Unit Test Report"&"_"&"v1.1"'
pk = ', '.join(f'{k} {v["tests"] - v["skipped"]}' for k, v in suite.items())
sx['B7'] = (f'logos {version}: back end (management service) {nb} functions and Workspaces {ne} functions, {total} UTCIDs (one per pytest test). '
            f'Whole suite of the same run: {whole["tests"]} tests, {whole["failures"] + whole["errors"]} failed, '
            f'{whole["skipped"]} skipped ({pk}).')
sx['B7'].alignment = Alignment(wrap_text=True, vertical='top')
sx.row_dimensions[7].height = 75
style_row = [copy(sx.cell(row=12, column=c)._style) for c in range(1, 10)]
for row_ in sx.iter_rows(min_row=12, max_row=sx.max_row):
    for c in row_:
        c.value, c.hyperlink = None, None
for i, f in enumerate(FUNCTIONS):
    r, s = 12 + i, f"'{f['code'][:31]}'"
    vals = [i + 1, f['code'], f'={s}!A7', f'={s}!C7', f'={s}!F7', f'={s}!L7', f'={s}!M7', f'={s}!N7', f'={s}!O7']
    for col, v in enumerate(vals, 1):
        c = sx.cell(row=r, column=col, value=v)
        c._style = copy(style_row[col - 1])
        plain(c)
    link(sx.cell(row=r, column=2), f['code'][:31])
end = 11 + len(FUNCTIONS)
t = end + 1
sx.cell(row=t, column=2, value='Sub total')
for col in range(3, 10):
    L = get_column_letter(col)
    sx.cell(row=t, column=col, value=f'=SUM({L}12:{L}{end})')
for k, (label, f_) in enumerate([('Test coverage', f'=(C{t}+D{t})*100/I{t}'), ('Test successful coverage', f'=C{t}*100/I{t}'),
                                 ('Normal case', f'=F{t}*100/I{t}'), ('Abnormal case', f'=G{t}*100/I{t}'),
                                 ('Boundary case', f'=H{t}*100/I{t}')]):
    sx.cell(row=t + 2 + k, column=2, value=label)
    sx.cell(row=t + 2 + k, column=4, value=f_).number_format = '0.0'
    sx.cell(row=t + 2 + k, column=5, value='%')
sx.column_dimensions['B'].width = 30
# the template pie charts read the Sub total row of the sample; point them at ours, below the coverage rows
for ch in sx._charts:
    a = ch.anchor
    shift = max(0, t + 8 - a._from.row)
    a._from.row += shift
    if hasattr(a, 'to') and a.to is not None:
        a.to.row += shift
    for se in ch.series:
        if se.val is None or se.val.numRef is None:
            continue
        ref = se.val.numRef
        ref.f = re.sub(r'\$(\d+)', f'${t}', ref.f)
        ref.numCache = None

wb.remove(proto)
wb.active = wb.sheetnames.index('Cover')
# As in the FI2M sample: the Cover is upright, and every sheet link is blue (never the purple of
# a visited link)
for row in wb['Cover'].iter_rows():
    for c in row:
        if c.value is not None and c.font.i:
            f = c.font
            c.font = Font(name=f.name, size=f.sz, bold=f.b, underline=f.u, color=f.color)
for ws in (wb['Functions'], wb['Statistics']):
    for row in ws.iter_rows():
        for c in row:
            if c.hyperlink is not None:
                f = c.font
                c.font = Font(name=f.name, size=f.sz, bold=f.b, underline='single', color='FF0000FF')

wb.save(out)
print(len(DEFECTS), 'defects'); print(len(FUNCTIONS), 'functions', total, 'UTCIDs', 'whole suite', whole)
