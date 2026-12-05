"""Fill the school template "Report5_Test Report.xlsx" from the API test runs of run_test_cases_v2.py.

usage: build_report5_test_report.py TEMPLATE.xlsx SCOPE.xlsx OUT.xlsx ROUND1.json ROUND2.json ROUND3.json

SCOPE is the published Report 5 Test Cases workbook: its sheet "Test Cases" fixes the release scope
(the TC ids) and its sheet "Commitment" gives the name of each committed item. Each committed feature
gets one sheet; the state transitions of a project and of a Research Run and the NFRs get one sheet each.
Case wording follows the last round; every round keeps its own result, date and tester.
Sheet "Feature 1" of the template is the style source of every sheet it adds.
"""
import json
from pathlib import Path
import sys
from copy import copy
from datetime import date

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.hyperlink import Hyperlink


def link(cell, sheet):
    """Internal link to another sheet, styled like the FI2M sample: blue and underlined."""
    cell.hyperlink = Hyperlink(ref=cell.coordinate, location=f"'{sheet}'!A1")
    cell.font = Font(name=cell.font.name, size=cell.font.sz, bold=cell.font.b, color='FF0000FF', underline='single')


def plain(cell):
    """Ordinary list text, as in the sample: black, no underline."""
    cell.font = Font(name=cell.font.name, size=cell.font.sz, bold=cell.font.b, italic=cell.font.i)

tpl, scope_path, out, *round_paths = sys.argv[1:]
runs = [json.load(open(p)) for p in round_paths]
rounds = [{x['id']: x for x in r['results']} for r in runs]
versions = [r['version'].split()[-1] for r in runs]

PROJECT = 'Design and Evaluation of an AI Data Agent for Automated Data Analysis Using User-Provided Datasets'
CODE = 'FA26SE115'
TEAM = 'Ngô Thành Đạt, Lê Vũ Phương Hòa, Trần Phú Thịnh, Uông Tuấn Vũ'
VERSION = 'v1.0'

scope = openpyxl.load_workbook(scope_path, data_only=True)
ids = [r[0] for r in scope['Test Cases'].iter_rows(values_only=True) if r[0] and str(r[0]).startswith('TC-')]
names = {r[0]: r[2] for r in scope['Commitment'].iter_rows(min_row=12, values_only=True) if r[0]}
last = rounds[-1]
missing = [i for i in ids if any(i not in rd for rd in rounds)]
if missing:
    sys.exit(f'cases missing from a round: {missing}')

# Sheet of each committed item: (sheet title <= 31 chars, test requirement shown in B3)
FEATURE_SHEETS = {
    'F-01': ('Account and Access', 'Users sign in with a one-time code sent to their email, sign out, and only reach the functions of their role (UC-01, UC-02, UC-55; BR-01, BR-02).'),
    'F-02': ('Project Workspace', 'A Project Manager creates a project, invites members, keeps at least one Project Manager and edits settings with optimistic versions; outsiders cannot see the project (UC-06, UC-07, UC-12 to UC-14; BR-02, BR-03).'),
    'F-03': ('Research Data', 'Members upload CSV datasets as versions, preview and download them unchanged; empty, unsupported or unauthorised uploads are refused (UC-18, UC-19; BR-16).'),
    'F-04': ('Research Case and Run', 'A Research Case with a valid intent and a frozen dataset version starts a Research Run whose progress can be tracked; Reviewers cannot start runs (UC-24, UC-26; BR-07, BR-16).'),
    'F-05': ('Human Control and AI Decision', 'Project Managers and Researchers direct the AI Principal Investigator, see only their own Decision Inbox and run in the interaction mode of the project (UC-29, UC-30, UC-32; BR-21, BR-25, BR-31).'),
    'F-06': ('Dataset Assessment', 'The data stage works on a classified dataset whose personal columns are marked by authorised members only (UC-19; BR-18, BR-19).'),
    'F-07': ('Hypothesis Generation', 'A hypothesis is selected only from a finished, accepted research package with the right hash; outsiders cannot read run artifacts (UC-43, UC-44, UC-47; BR-11, BR-13).'),
    'F-08': ('Experiment Design', 'A locked analysis plan changes only through a case amendment with a reason; unfinished stages cannot be sent back (UC-25, UC-44; BR-10, BR-13).'),
    'F-09': ('Execution and Evidence', 'Each research action is written to the ledger, exploration waits for the data split, and artifacts are served only to members (UC-40, UC-47; BR-48, BR-49).'),
    'F-10': ('Scientific Paper', 'The writing stage keeps document versions with optimistic locking, checks claims and accepts only the right research package (UC-41; BR-63).'),
    'F-11': ('Independent Review', 'A Project Manager assigns a Reviewer of the project; the Reviewer comments and may decline with a reason (UC-17, UC-48; BR-05, BR-06).'),
    'F-12': ('Budget and Cost', 'The Project Manager reads the budget account and monthly usage; lowering a cap applies at once, raising it needs an approval (UC-51; BR-56).'),
    'F-13': ('Run Package and Release', 'Approvals and project activity are readable; a release needs a fresh sign-in and the Project Manager role; expired grants are refused (UC-52, UC-53; BR-60, BR-61).'),
    'F-14': ('Collaboration and Notification', 'Members read and mark notifications, keep notification preferences, answer invitations and search only what they may read (UC-04, UC-05, UC-07, UC-12, UC-13; BR-02).'),
    'F-15': ('Administration and Monitoring', 'The Platform Operator reads the overview, monitored services, audit chain, usage and settings without project content; normal users are refused (UC-54 to UC-56; BR-05, BR-06).'),
}
GROUP_SHEETS = {
    'Project Lifecycle': 'Every allowed change of the project status and the refused ones: Draft, Data ready, Researching, Completed and Archived (BR-03, BR-09).',
    'Research Run Lifecycle': 'Every allowed change of the Research Run status that does not need the AI model, and the refused ones by status and role (BR-02, BR-07 to BR-09, BR-73).',
    'Non-functional Requirements': 'Measured against the thresholds of the agreed NFRs: authentication time, code replay and session revocation, project boundaries and audit log.',
}
FUNCTION_OF_TYPE = {
    'Feature: main path': 'Main flow of the use case',
    'Feature: alternative flow': 'Alternative flow of the use case',
    'Feature: data or rule': 'Data and business rules (normal, boundary, abnormal)',
    'Feature: exception or permission': 'Rejected input and missing permission',
}


def sheet_of(case):
    c = case['covers']
    if c in FEATURE_SHEETS:
        return FEATURE_SHEETS[c][0]
    if c.startswith('NFR'):
        return 'Non-functional Requirements'
    return 'Project Lifecycle' if names[c].startswith('Project:') else 'Research Run Lifecycle'


def function_of(case):
    c = case['covers']
    if c in FEATURE_SHEETS:
        return FUNCTION_OF_TYPE[case['type']]
    return f"{c}: {names[c].split(': ', 1)[-1]}"


cases = [last[i] for i in ids]
# Case wording in the style of the FI2M sample ("Verify that ...", numbered full-sentence steps),
# kept beside this script; the facts (endpoints, data, status codes) are those of the run.
WORDING = {w['id']: w for w in json.load(open(Path(__file__).with_name('case_wording.json'), encoding='utf-8'))}
order = [FEATURE_SHEETS[k][0] for k in sorted(FEATURE_SHEETS)] + list(GROUP_SHEETS)
requirement = {v[0]: v[1] for v in FEATURE_SHEETS.values()} | GROUP_SHEETS
by_sheet = {s: [c for c in cases if sheet_of(c) == s] for s in order}
dates = [date.fromisoformat(r['started'][:10]) for r in runs]
issued = dates[-1]

wb = openpyxl.load_workbook(tpl)
proto = wb['Feature 1']
S = {k: copy(proto[c]._style) for k, c in dict(func='A11', id='A12', text='B12', res='F12', plain='G12').items()}
FUNC_FILL = PatternFill('solid', fgColor='FFCCFFFF')
WRAP = Alignment(wrap_text=True, vertical='top')


def put(ws, r, c, v, style):
    cell = ws.cell(row=r, column=c, value=v)
    cell._style = copy(S[style])
    return cell


# --- Cover
cv = wb['Cover']
cv['B4'], cv['B5'], cv['F4'], cv['F5'], cv['F6'] = PROJECT, CODE, TEAM, issued.strftime('%m/%d/%Y'), VERSION
cv['B6'] = '=B5&"_"&"Test Report"&"_"&F6'
# Record of change: earlier builds read from the git history of deliverables/, then the three rounds of this report
changes = [
    ('10/30/2026', 'v0.1', 'Initial system test report', 'A', 'Round 1 of 58 system test cases on the local stack, logos af201866', 'Report 3 (SRS), Report 5'),
    ('10/30/2026', 'v0.2', 'Rounds 2 and 3', 'M', 'Rounds 2 and 3 of the 58 system test cases, logos af201866', 'Report 5'),
    ('11/27/2026', 'v0.3', 'Rebuild from current code', 'M', 'Rounds 1-3 of 59 system test cases rebuilt from the code, logos 9e65ea8a', 'Report 3 (SRS), Report 5'),
    ('12/04/2026', 'v0.4', 'Test cases on template v2', 'M', f'Test cases rewritten to the v2 template: {len(ids)} API test cases', 'Report 5 Test Cases workbook'),
    (dates[0], 'v0.5', 'Round 1', 'M', f'First run of the {len(ids)} API test cases on logos {versions[0]}', 'Report 3 (SRS), Report 5 Test Cases workbook'),
    (dates[1], 'v0.6', 'Round 2', 'M', f'Defects of round 1 fixed; rerun on logos {versions[1]}', 'Report 5 section 3 (test runs)'),
    (dates[2], VERSION, 'Round 3', 'M', f'Rerun on the latest dev build logos {versions[2]} before the final review', 'Report 5, Report 6 (deployment)'),
]
for i, row in enumerate(changes):
    for j, v in enumerate(row):
        c = cv.cell(row=11 + i, column=1 + j, value=v.strftime('%m/%d/%Y') if isinstance(v, date) else v)
        c._style = copy(cv.cell(row=11, column=1 + j)._style)
        c.alignment = WRAP
        c.number_format = '@'  # template E11 carries a date format that viewers print as a '$'

# --- Test Cases list: one row per sheet
tc = wb['Test Cases']
tc['D3'], tc['D4'] = '=Cover!B4', '=Cover!B5'
tc['D5'] = (f'1. Server: logos {versions[-1]} (dev branch) on Docker Compose (deploy/docker-compose.dev.yml) on macOS; '
            'management API at http://127.0.0.1:8080/api/v1, AI stage services and runner as containers.\n'
            '2. Database: PostgreSQL 16 container of the same stack, migrated by Alembic at start.\n'
            '3. Client: Python requests script run_test_cases_v2.py with Origin http://localhost:3000, like the web application; '
            'no web browser (the web interface is not fully integrated yet).\n'
            '4. Email: local log sender; the one-time sign-in codes are read from the management container log.\n'
            '5. Accounts: new Project Manager, Researcher, Reviewer and outsider accounts per run; the default Platform Admin.\n'
            '6. Data: a small CSV dataset and a Markdown project file created by the script.\n'
            '7. AI model: no provider key is loaded, so cases that need the model to finish a stage are outside this release scope.')
tc['D5'].alignment = WRAP
st_row = [copy(tc.cell(row=9, column=c)._style) for c in range(2, 7)]
for row in tc.iter_rows(min_row=9, max_row=tc.max_row):
    for c in row:
        c.value, c.hyperlink = None, None
PRE = {
    'Project Lifecycle': 'A signed-in Project Manager owns the project.',
    'Research Run Lifecycle': 'A project with a dataset version; the roles named in each case are members.',
    'Non-functional Requirements': 'The whole stack is running; accounts are created by the script.',
}
for i, s in enumerate(order, 1):
    mine = by_sheet[s]
    desc = requirement[s]
    pre = PRE.get(s) or 'Signed-in members with the roles named in each case; ' + mine[0]['pre'][0].lower() + mine[0]['pre'][1:] + '.'
    for col, v in enumerate([i, s, s, desc, pre], 2):
        c = tc.cell(row=8 + i, column=col, value=v)
        c._style = copy(st_row[col - 2])
        c.alignment = WRAP
        plain(c)
    link(tc.cell(row=8 + i, column=4), s)

# --- one sheet per feature or group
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
    mine = by_sheet[s]
    for fn in dict.fromkeys(function_of(x) for x in mine):
        for col in range(1, 16):  # function band spans the whole table, as in the template
            put(ws, r, col, fn if col == 1 else None, 'func').fill = copy(FUNC_FILL)
        r += 1
        for x in (y for y in mine if function_of(y) == fn):
            put(ws, r, 1, x['id'], 'id')
            wd = WORDING[x['id']]
            for col, v in ((2, wd['description']), (3, wd['procedure']), (4, wd['expected']), (5, wd['precondition'])):
                put(ws, r, col, v, 'text').alignment = WRAP
            for k, rd in enumerate(rounds):  # round k fills its result, date and tester columns
                y = rd[x['id']]
                put(ws, r, 6 + 3 * k, y['result'], 'res')
                put(ws, r, 7 + 3 * k, date.fromisoformat(y['date']).strftime('%m/%d/%Y'), 'plain')
                put(ws, r, 8 + 3 * k, y['owner'], 'plain').alignment = WRAP
            notes = [f'Round {k + 1} ({versions[k]}): {rd[x["id"]]["note"]}' for k, rd in enumerate(rounds)
                     if rd[x['id']]['result'] != 'Passed']
            notes.append(f"{wd['note']} Covers {x['covers']}; {x['related']}.")
            put(ws, r, 15, '\n'.join(notes), 'text').alignment = WRAP
            r += 1
    end = r - 1
    ws['B4'] = f'=COUNTIF(A12:A{end},"TC-*")'
    for k, col in ((6, 'F'), (7, 'I'), (8, 'L')):  # each round counts its own column
        for L in 'BCDE':
            ws[f'{L}{k}'] = f'=COUNTIF(${col}$12:${col}${end},{L}$5)'
    for L, w in dict(A=12, B=34, C=42, D=36, E=26, H=16, K=16, N=16, O=48).items():
        ws.column_dimensions[L].width = w

# --- Test Statistics: figures of the last round
sx = wb['Test Statistics']
sx['C3'], sx['C4'], sx['G3'], sx['H5'] = PROJECT, CODE, TEAM, issued.strftime('%m/%d/%Y')
sx['H5'].number_format = 'mm/dd/yyyy'
sx['C5'] = '=C4&"_"&"Test Report"&"_"&"' + VERSION + '"'
sx['C6'] = (f'Release on logos {versions[-1]} (dev branch) includes {len(order)} test modules: 15 committed features, the project and '
            f'Research Run lifecycles and the agreed NFRs; {len(ids)} API test cases. Figures show round 3; '
            f'rounds 1 and 2 ran on {versions[0]} and {versions[1]}.')
sx['C6'].alignment = WRAP
sx.row_dimensions[6].height = 48
style = [copy(sx.cell(row=11, column=c)._style) for c in range(2, 9)]
for row in sx.iter_rows(min_row=11, max_row=sx.max_row):
    for c in row:
        c.value, c.hyperlink = None, None
for i, s in enumerate(order):
    q = f"'{s}'"
    vals = [i + 1, f'={q}!B2', f'={q}!B8', f'={q}!C8', f'={q}!D8', f'={q}!E8', f'={q}!B4']
    for col, v in enumerate(vals, 2):
        c = sx.cell(row=11 + i, column=col, value=v)
        c._style = copy(style[col - 2])
        plain(c)  # the sample's Test Statistics has no links
end = 10 + len(order)
t = end + 2
sx.cell(row=t, column=3, value='Sub total')
for col in 'DEFGH':
    sx[f'{col}{t}'] = f'=SUM({col}11:{col}{end})'
sx[f'C{t + 2}'], sx[f'E{t + 2}'], sx[f'F{t + 2}'] = 'Test coverage', f'=(D{t}+E{t})*100/(H{t}-G{t})', '%'
sx[f'C{t + 3}'], sx[f'E{t + 3}'], sx[f'F{t + 3}'] = 'Test successful coverage', f'=D{t}*100/(H{t}-G{t})', '%'
for k in (2, 3):  # coverage figures are blue in the sample
    sx[f'E{t + k}'].font = Font(name=sx[f'E{t + k}'].font.name, size=sx[f'E{t + k}'].font.sz, bold=sx[f'E{t + k}'].font.b, color='FF0000FF')
for k in (t + 2, t + 3):
    sx[f'E{k}'].number_format = '0.0'
sx.column_dimensions['C'].width = 32

del wb['Feature 1'], wb['Feature 2']
wb.active = 0
# Text colours as in the FI2M sample: content is black and upright, the template's green italic
# (its placeholder style) is not kept; only the Sheet Name links stay blue and underlined.
def black(cell, italic=None, bold=None):
    f = cell.font
    cell.font = Font(name=f.name, size=f.sz, bold=f.b if bold is None else bold,
                     italic=f.i if italic is None else italic, underline=f.u, color='FF000000')


for ws in wb.worksheets:
    if ws.title in ('Cover', 'Test Cases', 'Test Statistics'):
        for row in ws.iter_rows():
            for c in row:
                col = c.font.color
                if c.value is not None and col is not None and col.type == 'rgb' and col.rgb == 'FF008000':
                    black(c)
        continue
    for row in ws.iter_rows(min_row=11):  # case rows and function band rows of a feature sheet
        for c in row:
            if c.value is not None:
                black(c, italic=False)
for ref in ('C3', 'C4', 'C5', 'C6'):  # header values of Test Statistics are upright in the sample
    black(sx[ref], italic=False)
black(sx['G3'], italic=False, bold=False)  # the creators are a value, not a label
for ref in ('D3', 'D4', 'D5'):  # header values of Test Cases: black italic in the sample
    black(tc[ref])
black(sx['H5'])

wb.save(out)
for k, rd in enumerate(rounds):
    cnt = {v: sum(rd[i]['result'] == v for i in ids) for v in ('Passed', 'Failed', 'Pending', 'N/A')}
    print(f'round {k + 1} {versions[k]}', cnt)
print(len(order), 'sheets', len(ids), 'cases')
