"""Fill the SEP490 Test Cases workbook v2 from run results of run_test_cases_v2.py.

usage: build_test_cases_v2.py TEMPLATE.xlsx OUT.xlsx COMMITMENT.json RUN1.json [RUN2.json ...]

Rounds 1-3 of the sheet 'Test Cases' take the first, the middle and the last run; every run is a row
of the sheet 'Test Runs'. The note of each case gives how many runs passed it, so flaky cases show.
Formulas of the template are kept; only the typed cells are written.
"""
import json
import sys
from collections import Counter, OrderedDict

import openpyxl

tpl, out, commitment_path, *runs_paths = sys.argv[1:]
runs = [json.load(open(p)) for p in runs_paths]
commit = json.load(open(commitment_path))
wb = openpyxl.load_workbook(tpl)
TESTER = commit['tester']

# ---- Cover
c = wb['Cover']
c['B4'], c['F4'], c['B5'], c['F5'] = commit['project_name'], commit['creator'], 'FA26SE115', commit['issue_date']
c['B7'] = commit['software_version']
for i, row in enumerate(commit['record_of_change']):
    for j, v in enumerate(row):
        c.cell(row=11 + i, column=1 + j, value=v)

# ---- Commitment (rows 12..111, typed columns A-E only)
cm = wb['Commitment']
cm['D5'] = commit['committed_number']
for r in range(12, 112):
    for col in 'ABCDE':
        cm[f'{col}{r}'] = None
for i, it in enumerate(commit['items']):
    r = 12 + i
    cm[f'A{r}'], cm[f'B{r}'], cm[f'C{r}'], cm[f'D{r}'], cm[f'E{r}'] = it['id'], it['kind'], it['name'], it['workflow'], it['owner']

# ---- Test Cases: one heading row per committed item, then its cases
tcs = wb['Test Cases']
for r in range(6, 306):
    for col in 'ABCDEFGHIJKLMNOPQRSTUVWYZ':
        tcs[f'{col}{r}'] = None
by_id = OrderedDict()
for run in runs:
    for res in run['results']:
        by_id.setdefault(res['id'], []).append(res)
picks = [0, len(runs) // 2, len(runs) - 1] if len(runs) >= 3 else list(range(len(runs)))
names = {it['id']: it['name'] for it in commit['items']}
owner_of = {it['id']: it['owner'] for it in commit['items']}  # a case belongs to the owner of the item it covers
defect_of = {c: df['id'] for df in commit.get('defects', []) for c in df['cases']}
r = 6
last_cover = None
for tid, hist in by_id.items():
    first = hist[-1]  # the case text of the latest run
    if first['covers'] != last_cover:
        tcs[f'A{r}'] = f"{first['covers']} {names.get(first['covers'], '')}".strip()
        r += 1
        last_cover = first['covers']
    vals = [tid, first['desc'], first['covers'], first['type'], first['workflow'], first['level'], first['technique'],
            first['related'], first['pre'], first['procedure'], first['data'], first['expected'],
            first.get('auto', commit['auto_value']), owner_of.get(first['covers'], first['owner'])]
    for j, v in enumerate(vals):
        tcs.cell(row=r, column=1 + j, value=v)
    for k, ri in enumerate(picks):
        run_res = next((x for x in runs[ri]['results'] if x['id'] == tid), None)
        if run_res:
            tcs.cell(row=r, column=15 + 3 * k, value=run_res['result'])
            tcs.cell(row=r, column=16 + 3 * k, value=run_res['date'])
            tcs.cell(row=r, column=17 + 3 * k, value=TESTER)
    n_pass = sum(1 for x in hist if x['result'] == 'Passed')
    last = hist[-1]
    note = f"Passed in {n_pass} of {len(hist)} runs."
    if last['result'] != 'Passed':
        note += f" Last run: {last['note']}"
    tcs[f'Z{r}'] = note
    if tid in defect_of:
        tcs[f'Y{r}'] = defect_of[tid]
    r += 1

# ---- Test Runs
tr = wb['Test Runs']
tr['D4'] = commit['command']
for i, run in enumerate(runs):
    cnt = Counter(x['result'] for x in run['results'])
    row = [f'RUN-{i + 1:02d}', run['started'][:10], run.get('version', commit['software_version']), commit['environment'],
           commit.get('scope', 'All committed test cases'), len(run['results']), cnt['Passed'], cnt['Failed'],
           cnt['Pending'] + cnt['N/A'], run.get('evidence', ''), TESTER]
    for j, v in enumerate(row):
        tr.cell(row=6 + i, column=1 + j, value=v)

# ---- Demo Scenarios
ds = wb['Demo Scenarios']
for i, s in enumerate(commit.get('demo_scenarios', [])):
    for j, v in enumerate(s):
        ds.cell(row=6 + i, column=1 + j, value=v)

# ---- Test Statistics: typed cells
st = wb['Test Statistics']
open_defects = [df for df in commit.get('defects', []) if df['status'] == 'Open']
st['D9'] = sum(df['severity'] == 'Critical' for df in open_defects)
st['D10'] = sum(df['severity'] == 'Major' for df in open_defects)
for cell, v in commit.get('statistics', {}).items():
    st[cell] = v
for i in range(5):  # owner rows 76-80: the team, unused rows cleared
    st[f'B{76 + i}'] = commit['owners'][i] if i < len(commit['owners']) else None
mins = {'Feature': 7, 'Workflow': 1, 'Transition': 1}
for i in range(5):  # workflow blocks at rows 47, 52, 57, 62, 67
    top = 47 + 5 * i
    wf = commit['workflows'][i] if i < len(commit['workflows']) else None
    st[f'B{top}'] = wf
    items = [it for it in commit['items'] if wf and it['workflow'] == wf]
    for k, kind in enumerate(['Feature', 'Workflow', 'Transition']):
        st[f'C{top + 1 + k}'] = sum(mins[kind] for it in items if it['kind'] == kind) if wf else None
# use cases of Report 3 counted completed when at least one test case citing them passed in the last run
import re
uc_all = commit.get('use_cases_submitted')
if uc_all:
    done = set()
    for tid, hist in by_id.items():
        if hist[-1]['result'] == 'Passed':
            done |= set(re.findall(r'UC-\d+', hist[-1].get('related', '')))
    st['D7'] = round(len(done) / uc_all, 4)
    st['D8'] = len(done)

wb.save(out)
print('saved', out, 'cases', len(by_id), 'runs', len(runs))
