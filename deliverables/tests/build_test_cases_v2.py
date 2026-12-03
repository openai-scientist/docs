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
r = 6
last_cover = None
for tid, hist in by_id.items():
    first = hist[0]
    if first['covers'] != last_cover:
        tcs[f'A{r}'] = f"{first['covers']} {names.get(first['covers'], '')}".strip()
        r += 1
        last_cover = first['covers']
    vals = [tid, first['desc'], first['covers'], first['type'], first['workflow'], first['level'], first['technique'],
            first['related'], first['pre'], first['procedure'], first['data'], first['expected'],
            commit['auto_value'], first['owner']]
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
    r += 1

# ---- Test Runs
tr = wb['Test Runs']
tr['D4'] = commit['command']
for i, run in enumerate(runs):
    cnt = Counter(x['result'] for x in run['results'])
    row = [f'RUN-{i + 1:02d}', run['started'][:10], commit['software_version'], commit['environment'],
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
for cell, v in commit.get('statistics', {}).items():
    st[cell] = v
for i, name in enumerate(commit['owners']):
    st[f'B{76 + i}'] = name
for i, wf in enumerate(commit['workflows']):
    st[f'B{47 + 5 * i}'] = wf

wb.save(out)
print('saved', out, 'cases', len(by_id), 'runs', len(runs))
