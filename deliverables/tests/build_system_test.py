"""Fill the school template "Report5_Test Report.xlsx" from the API test run of the Workspace edition.

usage: build_system_test.py TEMPLATE.xlsx JUNIT_DIR WORDING.json VERSION OUT.xlsx [UCMAP.json]

Test cases come from system_spec.py: every test function of the listed integration files is one TC. The
result of each TC is that of the real pytest run (JUnit XML, one file per test folder, in JUNIT_DIR); the
wording (description, procedure, expected result, precondition) is read from WORDING.json, keyed by
"<folder>/<file>::<test>". One sheet per feature group; sheet "Feature 1" of the template is the style source.
UCMAP.json, if given, receives the TC-UC map used by chapter V of Report 7.
"""
import ast
from test_owner import owner
import glob
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from copy import copy
from datetime import datetime

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.hyperlink import Hyperlink

from system_spec import MODULES

tpl, junit_dir, wording_path, version, out, *rest = sys.argv[1:]
LOGOS_TESTS = os.environ.get('LOGOS_TESTS', '/Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos'
                             '/services/management/tests/integration')
PROJECT = 'Design and Evaluation of an AI Data Agent for Automated Data Analysis Using User-Provided Datasets'
CODE = 'FA26SE115'
TEAM = 'Ngô Thành Đạt'
VERSION = 'v2.0'
TESTER = {m: TEAM for m, _, _ in MODULES}
WRAP = Alignment(wrap_text=True, vertical='top')


def link(cell, sheet):
    cell.hyperlink = Hyperlink(ref=cell.coordinate, location=f"'{sheet}'!A1")
    cell.font = Font(name=cell.font.name, size=cell.font.sz, bold=cell.font.b, color='FF0000FF', underline='single')


def plain(cell):
    cell.font = Font(name=cell.font.name, size=cell.font.sz, bold=cell.font.b, italic=cell.font.i)


# tests behind these markers are deselected by the run command, so they have no result
SKIP_MARKS = ('mark.bench', 'mark.slow', 'mark.live')


def runs(n):
    return n.name.startswith('test_') and not any(m in ast.unparse(d) for d in n.decorator_list for m in SKIP_MARKS)


def tests_of(path):
    tree = ast.parse(open(path).read())
    fn = (ast.FunctionDef, ast.AsyncFunctionDef)
    return [n.name for n in tree.body if isinstance(n, fn) and runs(n)] + \
           [m.name for c in tree.body if isinstance(c, ast.ClassDef) for m in c.body if isinstance(m, fn) and runs(m)]


# ---- results of the run: a parametrised test passes only if all its cases pass; a skipped one is N/A
res, when = {}, None
for path in glob.glob(os.path.join(junit_dir, '*.xml')):
    root = ET.parse(path).getroot()
    for s in root.iter('testsuite'):
        t = datetime.fromisoformat(s.get('timestamp')).replace(tzinfo=None)
        when = max(when, t) if when else t
    for tc in root.iter('testcase'):
        key = (tc.get('classname').split('integration.', 1)[-1], re.sub(r'\[.*', '', tc.get('name')))
        o = 'Failed' if tc.find('failure') is not None or tc.find('error') is not None else 'N/A' if tc.find('skipped') is not None else 'Passed'
        prev = res.get(key)
        res[key] = o if prev in (None, 'Passed') or o == 'Failed' else prev

WORDING = {w['key']: w for w in json.load(open(wording_path, encoding='utf-8'))}

cases, n = [], 0  # (module, band, id, key, result, ucs)
for module, _, files in MODULES:
    for f, ucs in files:
        band = ', '.join(ucs)
        for t in tests_of(os.path.join(LOGOS_TESTS, f + '.py')):
            key = f'{f}::{t}'
            r = res.get((f.replace('/', '.'), t))
            if r is None:
                sys.exit(f'no result for {key}')
            if key not in WORDING:
                sys.exit(f'no wording for {key}')
            n += 1
            cases.append((module, band, f'TC-{n:03d}', key, r, ucs))
order = [m for m, _, _ in MODULES]
requirement = {m: d for m, d, _ in MODULES}
day = when.strftime('%m/%d/%Y')

wb = openpyxl.load_workbook(tpl)
proto = wb['Feature 1']
S = {k: copy(proto[c]._style) for k, c in dict(func='A11', id='A12', text='B12', res='F12', plain='G12').items()}
FUNC_FILL = PatternFill('solid', fgColor='FFCCFFFF')


def put(ws, r, c, v, style):
    cell = ws.cell(row=r, column=c, value=v)
    cell._style = copy(S[style])
    return cell


# --- Cover
cv = wb['Cover']
cv['B4'], cv['B5'], cv['F4'], cv['F5'], cv['F6'] = PROJECT, CODE, TEAM, day, VERSION
cv['B6'] = '=B5&"_"&"Test Report"&"_"&F6'
changes = [
    ('10/30/2026', 'v0.1', 'Initial system test report', 'A', 'Round 1 of 58 system test cases on the local stack, logos af201866', 'Report 3 (SRS), Report 5'),
    ('11/27/2026', 'v0.3', 'Rebuild from current code', 'M', 'Rounds 1-3 of 59 system test cases rebuilt from the code, logos 9e65ea8a', 'Report 3 (SRS), Report 5'),
    ('12/05/2026', 'v1.0', 'Round 3', 'M', '113 API test cases of the Research Run system, logos 295426c3', 'Report 5, Report 6 (deployment)'),
    (day, VERSION, 'Rebuilt for the Workspace system', 'M',
     f'{len(cases)} API test cases in {len(order)} feature groups (four Workspaces and the shared functions) on logos {version}; '
     'Research Run and AI stage cases removed', 'Report 7 chapter III (use cases), chapter V'),
]
for i, row in enumerate(changes):
    for j, v in enumerate(row):
        c = cv.cell(row=11 + i, column=1 + j, value=v)
        c._style = copy(cv.cell(row=11, column=1 + j)._style)
        c.alignment = WRAP
        c.number_format = '@'
for row in cv.iter_rows(min_row=11 + len(changes), max_row=cv.max_row):
    for c in row:
        c.value = None

# --- Test Cases list: one row per sheet
tc = wb['Test Cases']
tc['D3'], tc['D4'] = '=Cover!B4', '=Cover!B5'
tc['D5'] = (f'1. Server: logos {version} (dev branch), management service started in process by the test harness '
            '(FastAPI application with its real routes, permissions and validation).\n'
            '2. Database: a fresh database per test, migrated to the current schema.\n'
            '3. Client: HTTP requests through the FastAPI test client with the Origin of the web application.\n'
            '4. Accounts: Project Manager, Researcher, Reviewer, outsider and Platform Admin accounts created in each test.\n'
            '5. AI model: scripted model replies; no model provider is called.\n'
            '6. External services (email, object storage, Google, external databases) are replaced by test doubles.\n'
            '7. Command: uv run --package management pytest tests/integration/<folder> -m "not slow and not live and not bench" --junitxml=<folder>.xml')
tc['D5'].alignment = WRAP
tc.row_dimensions[5].height = 150  # seven wrapped lines of the setup text
st_row = [copy(tc.cell(row=9, column=c)._style) for c in range(2, 7)]
for row in tc.iter_rows(min_row=9, max_row=tc.max_row):
    for c in row:
        c.value, c.hyperlink = None, None
for i, s in enumerate(order, 1):
    pre = 'Signed-in members with the roles named in each case.'
    for col, v in enumerate([i, s, s, requirement[s], pre], 2):
        c = tc.cell(row=8 + i, column=col, value=v)
        c._style = copy(st_row[col - 2])
        c.alignment = WRAP
        plain(c)
    link(tc.cell(row=8 + i, column=4), s)
    tc.row_dimensions[8 + i].height = 14 * (len(requirement[s]) // 36 + 1)  # the description column wraps at about 36 characters

# --- one sheet per feature group
for s in order:
    ws = wb.copy_worksheet(proto)
    ws.title = s
    for row in ws.iter_rows(min_row=11, max_row=ws.max_row):
        for c in row:
            c.value = None
            c._style = copy(S['plain']) if c.column <= 15 else c._style
    for k in range(11, ws.max_row + 1):
        ws.row_dimensions[k].height = None
    ws['B2'], ws['B3'] = s, requirement[s]
    ws['B3'].alignment = WRAP
    ws.row_dimensions[3].height = 45
    r = 11
    mine = [c for c in cases if c[0] == s]
    for band in dict.fromkeys(c[1] for c in mine):
        for col in range(1, 16):
            put(ws, r, col, f'Use cases {band}' if col == 1 else None, 'func').fill = copy(FUNC_FILL)
        r += 1
        for _, _, cid, key, result, _ in (c for c in mine if c[1] == band):
            wd = WORDING[key]
            put(ws, r, 1, cid, 'id')
            for col, v in ((2, wd['description']), (3, wd['procedure']), (4, wd['expected']), (5, wd['precondition'])):
                put(ws, r, col, v, 'text').alignment = WRAP
            put(ws, r, 6, result, 'res')
            put(ws, r, 7, day, 'plain')
            put(ws, r, 8, TESTER[s], 'plain').alignment = WRAP
            f, t = key.split('::')
            put(ws, r, 15, f'Owner: {owner(os.path.join(LOGOS_TESTS, f + ".py"), t)}. Automated API test {t} ({f}).', 'text').alignment = WRAP
            r += 1
    end = r - 1
    ws['B4'] = f'=COUNTIF(A12:A{end},"TC-*")'
    for k, col in ((6, 'F'), (7, 'I'), (8, 'L')):
        for L in 'BCDE':
            ws[f'{L}{k}'] = f'=COUNTIF(${col}$12:${col}${end},{L}$5)'
    for L, w in dict(A=14, B=34, C=42, D=36, E=26, H=16, K=16, N=16, O=40).items():
        ws.column_dimensions[L].width = w

# --- Test Statistics
sx = wb['Test Statistics']
sx['C3'], sx['C4'], sx['G3'], sx['H5'] = PROJECT, CODE, TEAM, day
sx['C5'] = '=C4&"_"&"Test Report"&"_"&"' + VERSION + '"'
sx['C6'] = (f'Release on logos {version} (dev branch): {len(order)} feature groups covering the four Workspaces and the shared '
            f'functions; {len(cases)} API test cases, one round on {day}.')
sx['C6'].alignment = WRAP
sx.row_dimensions[6].height = 48
style = [copy(sx.cell(row=11, column=c)._style) for c in range(2, 9)]
for row in sx.iter_rows(min_row=11, max_row=sx.max_row):
    for c in row:
        c.value, c.hyperlink = None, None
for i, s in enumerate(order):
    q = f"'{s}'"
    for col, v in enumerate([i + 1, f'={q}!B2', f'={q}!B6', f'={q}!C6', f'={q}!D6', f'={q}!E6', f'={q}!B4'], 2):
        c = sx.cell(row=11 + i, column=col, value=v)
        c._style = copy(style[col - 2])
        plain(c)
end = 10 + len(order)
t = end + 2
sx.cell(row=t, column=3, value='Sub total')
for col in 'DEFGH':
    sx[f'{col}{t}'] = f'=SUM({col}11:{col}{end})'
sx[f'C{t + 2}'], sx[f'E{t + 2}'], sx[f'F{t + 2}'] = 'Execution rate', f'=(D{t}+E{t})*100/(H{t}-G{t})', '%'
sx[f'C{t + 3}'], sx[f'E{t + 3}'], sx[f'F{t + 3}'] = 'Pass rate', f'=D{t}*100/(H{t}-G{t})', '%'
for k in (t + 2, t + 3):
    sx[f'E{k}'].number_format = '0.0'
sx.column_dimensions['C'].width = 32

del wb['Feature 1'], wb['Feature 2']
wb.active = 0
wb.save(out)

if rest:  # TC-UC map for chapter V
    json.dump([dict(id=c[2], module=c[0], ucs=c[5], result=c[4], key=c[3]) for c in cases], open(rest[0], 'w'), indent=1)
cnt = {v: sum(c[4] == v for c in cases) for v in ('Passed', 'Failed', 'N/A')}
print(len(order), 'sheets', len(cases), 'cases', cnt)
