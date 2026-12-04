"""Committed test cases of Report 5 (SEP490 Test Cases workbook v2), run against a live stack.

usage: run_test_cases_v2.py --out OUT.json [--api URL] [--only F-01,TR-03] [--no-llm]

Each test case is one TC row of the workbook: the decorator holds the row fields, the function
runs real HTTP calls and returns (verdict, note). verdict True/False/None = Passed/Failed/Pending.
Sign-in codes are read from the management container log (the local email sender logs each mail).
Cases that need a finished Research Run share one run started by the fixture in section F-04.
"""
import argparse
import io
import json
import re
import statistics
import subprocess
import sys
import time
import uuid
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

import requests

ap = argparse.ArgumentParser()
ap.add_argument('--out', required=True)
ap.add_argument('--api', default='http://127.0.0.1:8080/api/v1')
ap.add_argument('--origin', default='http://localhost:3000')
ap.add_argument('--container', default='logos-management-1')
ap.add_argument('--only', default='')
ap.add_argument('--no-llm', action='store_true', help='record the cases that need a Research Run as Pending')
ap.add_argument('--run-timeout', type=int, default=3600, help='seconds to wait for the shared Research Run')
ARGS = ap.parse_args()
API, ORIGIN = ARGS.api, ARGS.origin
TAG = uuid.uuid4().hex[:6]
CASES = []

# Owners: the package lead of Report 1 section 8 for features, the test lead for cross-cutting items.
HOA, DAT, THINH, VU = 'Lê Vũ Phương Hòa', 'Ngô Thành Đạt', 'Trần Phú Thịnh', 'Uông Tuấn Vũ'


def tc(tid, covers, type_, wf, level, technique, related, desc, pre, procedure, data_, expected, owner, auto='Auto'):
    def wrap(fn):
        CASES.append(dict(id=tid, covers=covers, type=type_, workflow=wf, level=level, technique=technique,
                          related=related, desc=desc, pre=pre, procedure=procedure, data=data_,
                          expected=expected, owner=owner, auto=auto, fn=fn))
        return fn
    return wrap


# ------------------------------------------------------------------ harness
class User:
    def __init__(self, email):
        self.email, self.s, self.csrf = email, requests.Session(), None
        self.s.headers['Origin'] = ORIGIN

    def call(self, method, path, **kw):
        h = kw.pop('headers', {})
        if self.csrf and method != 'GET':
            h['X-CSRF-Token'] = self.csrf
        return self.s.request(method, API + path, headers=h, timeout=60, **kw)

    def start(self, email=None):
        return self.call('POST', '/auth/email/start', json={'email': email or self.email})

    def verify(self, code):
        r = self.call('POST', '/auth/email/verify', json={'email': self.email, 'code': code})
        if r.ok:
            self.signed_at = time.time()  # start of the 300 s re-authentication window
            self.csrf = self.call('GET', '/auth/csrf-token').json()['data'].get('csrf_token')
        return r

    def sign_in(self):
        deadline = time.time() + 70 * 60  # the hourly per-email code cap window
        while time.time() < deadline:
            st = self.start()
            if st.status_code == 429:  # rate limit of the test machine, not a verdict
                time.sleep(int(st.headers.get('Retry-After', 20)))
                continue
            try:
                r = self.verify(code_for(self.email, tries=10))
            except RuntimeError:
                time.sleep(30)
                continue
            if r.ok:
                return r
            time.sleep(30)
        raise RuntimeError(f'could not sign in {self.email}')

    def me(self):
        return data(self.call('GET', '/auth/me'))['user']


def code_for(email, tries=20):
    for _ in range(tries):
        log = subprocess.run(['docker', 'logs', '--since', '75m', ARGS.container], capture_output=True, text=True)
        text = log.stdout + log.stderr
        hits = [m.end() for m in re.finditer(re.escape(f'to {email}'), text)]
        if hits:
            m = re.search(r'(?:Sign-in code|code)[^0-9]{0,40}?(\d{6})\b', text[hits[-1]:hits[-1] + 1500])
            if m:
                return m.group(1)
        time.sleep(0.5)
    raise RuntimeError(f'no code in the log for {email}')


def data(r):
    try:
        return r.json().get('data')
    except ValueError:
        return None


def expect(r, *codes):
    ok = r.status_code in codes
    return ok, f'HTTP {r.status_code}' + ('' if ok else f' {r.text[:160]}')


def P(path):
    return f"/projects/{ctx['pid']}{path}"


CSV = b'id,group,age,score\n' + b''.join(f'{i},{"ab"[i % 2]},{20 + i % 30},{i * 1.5}\n'.encode() for i in range(1, 61))
ctx = {}
pm = User(f'pm.{TAG}@example.com')
rs = User(f'researcher.{TAG}@example.com')
rv = User(f'reviewer.{TAG}@example.com')
out = User(f'outsider.{TAG}@example.com')
admin = User('admin@example.com')

S, I_, C_ = 'System', 'Integration', 'Component'
UCT, EP, BV, DT, ST = 'Use case testing', 'Equivalence partitioning', 'Boundary value', 'Decision table', 'State transition'
MAIN, ALT, RULE, EXC = 'Feature: main path', 'Feature: alternative flow', 'Feature: data or rule', 'Feature: exception or permission'

# ================================================================== F-01 Account and Access (FE-01)
F = 'F-01'


@tc('TC-001', F, MAIN, '–', S, UCT, 'UC-01, BR-01', 'Sign in with the emailed code',
    'Email address has no account', '1. POST /auth/email/start\n2. Read the code from the mail\n3. POST /auth/email/verify\n4. GET /auth/me',
    'pm.<tag>@example.com', 'Session opens; /auth/me returns the same email; no password asked', HOA)
def _():
    r = pm.sign_in()
    me = pm.call('GET', '/auth/me')
    return r.ok and me.ok and data(me)['user']['email'] == pm.email, f'verify {r.status_code}, me {me.status_code}'


@tc('TC-002', F, ALT, '–', S, UCT, 'UC-02', 'Sign out ends the session',
    'Signed in', '1. Sign in a second session\n2. POST /auth/logout\n3. GET /auth/me', 'logout.<tag>@example.com',
    '/auth/me answers 401 after logout', HOA)
def _():
    u = User(f'logout.{TAG}@example.com')
    u.sign_in()
    r = u.call('POST', '/auth/logout')
    me = u.call('GET', '/auth/me')
    return r.ok and me.status_code == 401, f'logout {r.status_code}, me {me.status_code}'


@tc('TC-003', F, RULE, '–', I_, EP, 'UC-01, BR-01', 'A code works once (normal partition: first use)',
    'Sign-in started', '1. POST /auth/email/start\n2. POST /auth/email/verify with the code', 'Valid 6-digit code',
    'Session opens (200)', HOA)
def _():
    u = User(f'once.{TAG}@example.com')
    u.start()
    ctx['once_code'] = code_for(u.email)
    return expect(u.verify(ctx['once_code']), 200)


@tc('TC-004', F, RULE, '–', I_, BV, 'UC-01, BR-01', 'Reuse a code that was already used (boundary: second use)',
    'Code used once', '1. POST /auth/email/verify again with the same code', 'Same code as TC-003',
    'Refused (400/401/422); no session', HOA)
def _():
    return expect(User(f'once.{TAG}@example.com').verify(ctx['once_code']), 400, 401, 422)


@tc('TC-005', F, RULE, '–', I_, EP, 'UC-01, BR-01', 'Sign in with a wrong code (abnormal partition)',
    'Sign-in started', '1. POST /auth/email/start\n2. POST /auth/email/verify with 000000', 'Code 000000',
    'Refused (400/401/422); no session', HOA)
def _():
    u = User(f'wrong.{TAG}@example.com')
    u.start()
    r = u.verify('000000')
    me = u.call('GET', '/auth/me')
    return r.status_code in (400, 401, 422) and me.status_code == 401, f'verify {r.status_code}, me {me.status_code}'


@tc('TC-006', F, EXC, '–', I_, EP, 'UC-01', 'Start sign-in with an invalid email address (rejected input)',
    'None', '1. POST /auth/email/start with "not-an-email"', 'not-an-email', 'Validation error (422)', HOA)
def _():
    return expect(User('x').start('not-an-email'), 400, 422)


@tc('TC-007', F, EXC, '–', I_, DT, 'UC-55, BR-02', 'A normal user opens the user administration (missing permission)',
    'Signed in as a user without a platform role', '1. GET /users', 'Researcher session', 'Refused (403)', HOA)
def _():
    rs.sign_in()
    return expect(rs.call('GET', '/users'), 403)


# ================================================================== F-02 Project Workspace (FE-02)
F = 'F-02'


@tc('TC-008', F, MAIN, '–', S, UCT, 'UC-06, BR-03', 'Create a project',
    'Signed in', '1. POST /projects with name, description, domain\n2. GET /projects/{id}', 'Name "Test case <tag>"',
    'Project created; creator is owner and Project Manager', HOA)
def _():
    r = pm.call('POST', '/projects', json={'name': f'Test case {TAG}', 'description': 'Report 5 run', 'domain': 'health'})
    if r.ok:
        ctx['pid'] = data(r)['id']
    m = pm.call('GET', P('/access-context')) if r.ok else r
    return r.ok and m.ok, f'create {r.status_code}, access {m.status_code}'


@tc('TC-009', F, ALT, '–', S, UCT, 'UC-12, UC-13', 'Invite a Researcher who accepts the invitation',
    'Project exists; invitee has an account', '1. POST /members with email and role researcher\n2. As invitee GET /invitations\n3. POST /invitations/{id}/accept\n4. GET the project',
    'researcher.<tag>@example.com', 'Invitee becomes an active member and opens the project', HOA)
def _():
    r = pm.call('POST', P('/members'), json={'email': rs.email, 'role': 'researcher'})
    inv = data(rs.call('GET', '/invitations')) or []
    mine = [i for i in inv if ctx['pid'] in json.dumps(i)]
    a = rs.call('POST', f"/invitations/{mine[0]['id']}/accept") if mine else r
    g = rs.call('GET', P(''))
    return r.ok and bool(mine) and a.ok and g.ok, f'invite {r.status_code}, accept {a.status_code}, get {g.status_code}'


@tc('TC-010', F, RULE, '–', I_, BV, 'UC-12, BR-03', 'The last active Project Manager cannot be removed',
    'Project has one Project Manager', '1. GET /members\n2. DELETE /members/{own membership}', 'Own membership id',
    'Refused (409/422); the Project Manager stays', HOA)
def _():
    me = pm.me()
    mem = data(pm.call('GET', P('/members'))) or []
    mine = [m for m in mem if me['id'] in json.dumps(m)]
    r = pm.call('DELETE', P(f"/members/{mine[0]['id']}")) if mine else None
    if r is None:
        return False, 'own membership not found'
    return expect(r, 400, 403, 409, 422)


@tc('TC-011', F, RULE, '–', I_, ST, 'UC-14', 'Save settings with a stale version',
    'Settings saved once', '1. GET /settings\n2. PATCH settings/general with version v\n3. PATCH again with version v', 'timezone UTC',
    'First save 200; second save 409 and old values kept', HOA)
def _():
    snap = data(pm.call('GET', P('/settings')))
    sec = 'general'
    vals = dict(snap['sections'][sec], timezone='UTC' if snap['sections'][sec].get('timezone') != 'UTC' else 'Asia/Bangkok')
    a = pm.call('PATCH', P(f'/settings/{sec}'), json={'version': snap['version'], 'values': vals})
    b = pm.call('PATCH', P(f'/settings/{sec}'), json={'version': snap['version'], 'values': vals})
    return a.ok and b.status_code == 409, f'first {a.status_code}, second {b.status_code}'


@tc('TC-012', F, RULE, '–', I_, EP, 'UC-07, BR-02', 'A non-member cannot see that a project exists',
    'Project exists; outsider is not a member', '1. As outsider GET /projects\n2. GET /projects/{id}', 'outsider.<tag>@example.com',
    'Project not listed; GET answers 404 with no project data', HOA)
def _():
    out.sign_in()
    lst = out.call('GET', '/projects')
    g = out.call('GET', P(''))
    return ctx['pid'] not in lst.text and g.status_code == 404, f'list {lst.status_code}, get {g.status_code}'


@tc('TC-013', F, EXC, '–', I_, EP, 'UC-06', 'Create a project without a name (rejected input)',
    'Signed in', '1. POST /projects with name ""', 'Empty name', 'Validation error (422)', HOA)
def _():
    return expect(pm.call('POST', '/projects', json={'name': ''}), 422)


@tc('TC-014', F, EXC, '–', I_, DT, 'UC-14, BR-02', 'A Researcher changes project settings (missing permission)',
    'Researcher is a member', '1. As Researcher PATCH /settings/general', 'Researcher session', 'Refused (403)', HOA)
def _():
    snap = data(pm.call('GET', P('/settings')))
    return expect(rs.call('PATCH', P('/settings/general'), json={'version': snap['version'], 'values': snap['sections']['general']}), 403)


# ================================================================== F-03 Research Data (FE-03)
F = 'F-03'


@tc('TC-015', F, MAIN, 'WF-01', S, UCT, 'UC-18, BR-16', 'Upload a valid CSV dataset',
    'Researcher is a member', '1. POST /datasets with name and file\n2. GET /datasets/{id}/versions', '60-row CSV id,group,age,score',
    'Dataset and version 1 created', DAT)
def _():
    r = rs.call('POST', P('/datasets'), data={'name': f'scores-{TAG}'}, files={'file': ('scores.csv', io.BytesIO(CSV), 'text/csv')})
    d = data(r) or {}
    ctx['did'] = d.get('id') or d.get('dataset', {}).get('id')
    vs = data(rs.call('GET', P(f"/datasets/{ctx['did']}/versions"))) or []
    ctx['vid'] = vs[0]['id'] if vs else None
    return r.ok and len(vs) == 1, f'upload {r.status_code}, {len(vs)} versions'


@tc('TC-016', F, ALT, 'WF-01', S, UCT, 'UC-18, BR-16', 'Upload a second version of the dataset',
    'Dataset exists', '1. POST /datasets/{id}/versions with a new file\n2. GET versions', 'CSV with one more row',
    'Two versions; version 1 unchanged', DAT)
def _():
    r = rs.call('POST', P(f"/datasets/{ctx['did']}/versions"), files={'file': ('scores-v2.csv', io.BytesIO(CSV + b'61,a,40,91.5\n'), 'text/csv')})
    vs = data(rs.call('GET', P(f"/datasets/{ctx['did']}/versions"))) or []
    return r.ok and len(vs) == 2 and ctx['vid'] in json.dumps(vs), f'upload {r.status_code}, {len(vs)} versions'


@tc('TC-017', F, RULE, 'WF-01', I_, EP, 'UC-19', 'Preview the first rows of a version',
    'Version exists', '1. GET /versions/{v}/preview', 'Version 1', 'Columns id, group, age, score and rows returned', DAT)
def _():
    r = rs.call('GET', P(f"/datasets/{ctx['did']}/versions/{ctx['vid']}/preview"))
    return r.ok and 'score' in r.text, f'HTTP {r.status_code}'


@tc('TC-018', F, RULE, 'WF-01', I_, EP, 'UC-19, BR-16', 'Download a version unchanged',
    'Version exists', '1. GET /versions/{v}/download', 'Version 1', 'Bytes equal the uploaded file', DAT)
def _():
    r = rs.call('GET', P(f"/datasets/{ctx['did']}/versions/{ctx['vid']}/download"))
    return r.ok and r.content == CSV, f'HTTP {r.status_code}, {len(r.content)} bytes'


@tc('TC-019', F, RULE, 'WF-01', I_, BV, 'UC-18', 'Upload an empty CSV (boundary: zero rows)',
    'Researcher is a member', '1. POST /datasets with a header-only CSV', 'id,group,age,score with no rows',
    'Refused (400/422); no dataset created', DAT)
def _():
    before = len(data(rs.call('GET', P('/datasets'))) or [])
    r = rs.call('POST', P('/datasets'), data={'name': f'empty-{TAG}'}, files={'file': ('empty.csv', io.BytesIO(b''), 'text/csv')})
    after = len(data(rs.call('GET', P('/datasets'))) or [])
    return r.status_code in (400, 413, 415, 422) and after == before, f'HTTP {r.status_code}, datasets {before}->{after}'


@tc('TC-020', F, EXC, 'WF-01', I_, EP, 'UC-18', 'Upload a file in an unsupported format (rejected input)',
    'Researcher is a member', '1. POST /datasets with a .exe file', 'tool.exe', 'Refused (400/415/422); nothing stored', DAT)
def _():
    return expect(rs.call('POST', P('/datasets'), data={'name': f'bad-{TAG}'},
                          files={'file': ('tool.exe', io.BytesIO(b'MZ\x90\x00' * 64), 'application/octet-stream')}), 400, 415, 422)


@tc('TC-021', F, EXC, 'WF-01', I_, DT, 'UC-18, BR-02', 'A non-member uploads a dataset (missing permission)',
    'Project exists', '1. As outsider POST /datasets', 'outsider session', 'Refused (403/404)', DAT)
def _():
    return expect(out.call('POST', P('/datasets'), data={'name': f'outsider-{TAG}'}, files={'file': ('a.csv', io.BytesIO(CSV), 'text/csv')}), 403, 404)


# ================================================================== F-12 Budget and Cost (FE-12)
def PB(path):
    return f"/projects/{ctx['pb']}{path}"


F = 'F-12'


@tc('TC-022', F, MAIN, 'WF-02', S, UCT, 'UC-51, BR-56', 'Project Manager reads the budget account and monthly usage',
    'A separate project "Budget <tag>" with the Researcher of TC-009 as member', '1. GET /budget-account\n2. GET /spending/usage', 'Current month', 'Account with cap and usage returned', HOA)
def _():
    # Budget cases use their own project: a lowered cap would stop the Research Runs of the main project.
    r = pm.call('POST', '/projects', json={'name': f'Budget {TAG}', 'description': 'Report 5 budget', 'domain': 'health'})
    ctx['pb'] = data(r)['id']
    pm.call('POST', PB('/members'), json={'email': rs.email, 'role': 'researcher'})
    inv = [i for i in (data(rs.call('GET', '/invitations')) or []) if ctx['pb'] in json.dumps(i)]
    if inv:
        rs.call('POST', f"/invitations/{inv[0]['id']}/accept")
    a = pm.call('GET', PB('/budget-account'))
    b = pm.call('GET', PB('/spending/usage'))
    ctx['budget'] = data(a) or {}
    return a.ok and b.ok, f'account {a.status_code}, usage {b.status_code}'


@tc('TC-023', F, ALT, 'WF-02', S, UCT, 'UC-51, BR-56', 'Lower an approved budget cap; it applies at once',
    'Budget account exists', '1. Researcher POST /allocations amount 1000\n2. Project Manager votes approve\n3. Project Manager POST /allocations amount -100\n4. GET /budget-account',
    'amount 1000, then -100', 'Cap 1000 after approval, then 900 without a new approval', HOA)
def _():
    asked = rs.call('POST', PB('/budget-account/allocations'), json={'amount': 1000, 'reason': 'Test cap'})
    rid = (data(asked) or {}).get('allocations', [{}])[0].get('approval_request_id')
    aps = data(pm.call('GET', PB('/approvals'))) or []
    dig = next((a['subject_digest'] for a in aps if a['id'] == rid), None)
    reauth(pm)  # a vote needs a sign-in confirmed in the last 300 s
    vote = pm.call('POST', PB(f'/approvals/{rid}/votes'), json={'outcome': 'approve', 'subject_digest': dig, 'version': 1})
    cap1 = (data(pm.call('GET', PB('/budget-account'))) or {}).get('cap')
    low = pm.call('POST', PB('/budget-account/allocations'), json={'amount': -100, 'reason': 'Test lower cap'})
    cap2 = (data(low) or {}).get('cap')
    return cap1 is not None and low.ok and cap2 == cap1 - 100, f'vote {vote.status_code}, cap {cap1} -> {cap2}'


@tc('TC-024', F, RULE, 'WF-02', I_, BV, 'UC-51, BR-56', 'Allocation amount 0 (boundary)',
    'Budget account exists', '1. POST /allocations with amount 0', 'amount 0', 'Refused (400/422)', HOA)
def _():
    return expect(pm.call('POST', PB('/budget-account/allocations'), json={'amount': 0}), 400, 422)


@tc('TC-025', F, RULE, 'WF-02', I_, EP, 'UC-51, BR-56', 'Raising the cap needs an approval (positive partition)',
    'Budget account exists', '1. POST /allocations with amount 1000 and a reason\n2. GET /approvals', 'amount 1000',
    'Accepted as a pending approval request; cap unchanged until approved', HOA)
def _():
    r = pm.call('POST', PB('/budget-account/allocations'), json={'amount': 1000, 'reason': 'Test raise'})
    ap_ = pm.call('GET', PB('/approvals'))
    return r.status_code in (200, 201, 202) and ap_.ok, f'allocation {r.status_code}, approvals {ap_.status_code}'


@tc('TC-026', F, RULE, 'WF-02', I_, EP, 'UC-51', 'Usage of a month in the wrong format',
    'Project exists', '1. GET /spending/usage?month=13-2026', 'month=13-2026', 'Validation error (400/422)', HOA)
def _():
    return expect(pm.call('GET', PB('/spending/usage'), params={'month': '13-2026'}), 400, 422)


@tc('TC-027', F, EXC, 'WF-02', I_, EP, 'UC-51', 'Allocation with a text amount (rejected input)',
    'Budget account exists', '1. POST /allocations with amount "ten"', 'amount "ten"', 'Validation error (422)', HOA)
def _():
    return expect(pm.call('POST', PB('/budget-account/allocations'), json={'amount': 'ten'}), 422)


@tc('TC-028', F, EXC, 'WF-02', I_, DT, 'UC-51, BR-02', 'A Researcher changes the budget (missing permission)',
    'Researcher is a member', '1. As Researcher POST /allocations', 'amount -1', 'Refused (403)', HOA)
def _():
    return expect(rs.call('POST', PB('/budget-account/allocations'), json={'amount': -1, 'reason': 'x'}), 403)


# ================================================================== F-14 Collaboration and Notification (FE-14)
F = 'F-14'


@tc('TC-029', F, MAIN, '–', S, UCT, 'UC-04, UC-05', 'Read notifications and mark all read',
    'Signed in', '1. GET /notifications\n2. POST /notifications/read-all\n3. GET /notifications/unread-count',
    'Researcher session', 'Unread count is 0 after read-all', THINH)
def _():
    a = rs.call('GET', '/notifications')
    b = rs.call('POST', '/notifications/read-all')
    n = (data(rs.call('GET', '/notifications/unread-count')) or {}).get('unread_count')
    return a.ok and b.ok and n == 0, f'{a.status_code}/{b.status_code}, count={n}'


@tc('TC-030', F, ALT, '–', S, UCT, 'UC-13', 'Invitee declines an invitation',
    'Invitation pending', '1. PM invites reviewer\n2. As reviewer GET /invitations\n3. POST /invitations/{id}/decline\n4. GET the project',
    'reviewer.<tag>@example.com', 'Invitation closed; the project stays hidden (404)', THINH)
def _():
    rv.sign_in()
    pm.call('POST', P('/members'), json={'email': rv.email, 'role': 'reviewer'})
    inv = [i for i in (data(rv.call('GET', '/invitations')) or []) if ctx['pid'] in json.dumps(i)]
    d = rv.call('POST', f"/invitations/{inv[0]['id']}/decline") if inv else None
    g = rv.call('GET', P(''))
    return bool(inv) and d.ok and g.status_code in (403, 404), f'invites {len(inv)}, project {g.status_code}'


@tc('TC-031', F, RULE, '–', I_, ST, 'UC-04', 'Notification preferences use optimistic versions',
    'Member of the project', '1. GET notification-preferences/me\n2. PATCH with version v\n3. PATCH again with version v',
    'comments in_app false', 'First save 200; second 409', THINH)
def _():
    v = (data(rs.call('GET', P('/notification-preferences/me'))) or {}).get('version')
    body = {'version': v, 'events': {'comments': {'in_app': False}}}
    a = rs.call('PATCH', P('/notification-preferences/me'), json=body)
    b = rs.call('PATCH', P('/notification-preferences/me'), json=body)
    return a.ok and b.status_code == 409, f'first {a.status_code}, second {b.status_code}'


@tc('TC-032', F, RULE, '–', I_, EP, 'UC-07, BR-02', 'Search returns only what the caller may read',
    'Project exists', '1. As member GET /search?q=<name>\n2. As outsider the same', 'q = project name',
    'Member finds the project; outsider finds nothing', THINH)
def _():
    q = {'q': f'Test case {TAG}'}
    a, b = rs.call('GET', '/search', params=q), out.call('GET', '/search', params=q)
    return a.ok and b.ok and ctx['pid'] in a.text and ctx['pid'] not in b.text, f'member {a.status_code}, outsider {b.status_code}'


@tc('TC-033', F, RULE, '–', I_, BV, 'UC-05', 'Mark an unknown notification as read (boundary: id not found)',
    'Signed in', '1. POST /notifications/{random id}/read', 'Random UUID', 'Not found (404)', THINH)
def _():
    return expect(rs.call('POST', f'/notifications/{uuid.uuid4()}/read'), 404)


@tc('TC-034', F, EXC, '–', I_, EP, 'UC-12', 'Invite with a role that does not exist (rejected input)',
    'Signed in as Project Manager', '1. POST /members with role "owner"', 'role owner', 'Validation error (422)', THINH)
def _():
    return expect(pm.call('POST', P('/members'), json={'email': out.email, 'role': 'owner'}), 422)


@tc('TC-035', F, EXC, '–', I_, DT, 'UC-12, BR-02', 'A Researcher invites a member (missing permission)',
    'Researcher is a member', '1. As Researcher POST /members', 'outsider email', 'Refused (403)', THINH)
def _():
    return expect(rs.call('POST', P('/members'), json={'email': out.email, 'role': 'researcher'}), 403)


# ================================================================== F-15 Administration and Monitoring (FE-15)
F = 'F-15'


@tc('TC-036', F, MAIN, '–', S, UCT, 'UC-56', 'Platform Operator opens the overview and monitored services',
    'Default admin account', '1. Sign in as admin@example.com\n2. GET /admin/overview\n3. GET /admin/log-monitoring/services',
    'admin@example.com', 'Overview and services returned', THINH)
def _():
    admin.sign_in()
    a = admin.call('GET', '/admin/overview')
    b = admin.call('GET', '/admin/log-monitoring/services')
    return a.ok and b.ok, f'{a.status_code}/{b.status_code}'


@tc('TC-037', F, ALT, '–', S, UCT, 'UC-56, BR-05', 'Platform Operator checks the audit chain',
    'Signed in as admin', '1. GET /audit\n2. GET /audit/integrity', 'None', 'Events listed; integrity check reports a valid chain', THINH)
def _():
    a = admin.call('GET', '/audit')
    b = admin.call('GET', '/audit/integrity')
    ok = b.ok and (data(b) or {}).get('ok', (data(b) or {}).get('valid', True)) is not False
    return a.ok and ok, f'audit {a.status_code}, integrity {b.status_code} {b.text[:80]}'


@tc('TC-038', F, RULE, '–', I_, DT, 'UC-54, BR-06', 'Platform Operator reads usage but not project content',
    'Admin is not a project member', '1. GET /admin/usage/projects\n2. GET a dataset of the project', 'Project of TC-008',
    'Usage listed; dataset refused (403/404)', THINH)
def _():
    a = admin.call('GET', '/admin/usage/projects')
    b = admin.call('GET', P(f"/datasets/{ctx['did']}"))
    return a.ok and b.status_code in (403, 404), f'usage {a.status_code}, dataset {b.status_code}'


@tc('TC-039', F, RULE, '–', I_, EP, 'UC-56', 'Read the platform settings and their schema',
    'Signed in as admin', '1. GET /admin/settings\n2. GET /admin/settings/schema', 'None', 'Both returned (200)', THINH)
def _():
    a, b = admin.call('GET', '/admin/settings'), admin.call('GET', '/admin/settings/schema')
    return a.ok and b.ok, f'{a.status_code}/{b.status_code}'


@tc('TC-040', F, RULE, '–', I_, BV, 'UC-56', 'Search monitoring events with an empty result window',
    'Signed in as admin', '1. GET /admin/log-monitoring/events?limit=1', 'limit=1', 'At most 1 event returned', THINH)
def _():
    r = admin.call('GET', '/admin/log-monitoring/events', params={'limit': 1})
    d = data(r)
    n = len(d if isinstance(d, list) else (d or {}).get('items', []))
    return r.ok and n <= 1, f'HTTP {r.status_code}, {n} events'


@tc('TC-041', F, EXC, '–', I_, EP, 'UC-55', 'Create a user with an invalid email (rejected input)',
    'Signed in as admin', '1. POST /users with email "bad"', 'email bad', 'Validation error (422)', THINH)
def _():
    return expect(admin.call('POST', '/users', json={'email': 'bad', 'display_name': 'X'}), 400, 422)


@tc('TC-042', F, EXC, '–', I_, DT, 'UC-56, BR-02', 'A normal user opens the admin overview (missing permission)',
    'Signed in as Researcher', '1. GET /admin/overview', 'Researcher session', 'Refused (403)', THINH)
def _():
    return expect(rs.call('GET', '/admin/overview'), 403)


# ================================================================== Project lifecycle (Report 3 section 4.4, TR-17..TR-28)
def new_project(label):
    r = pm.call('POST', '/projects', json={'name': f'Lifecycle {label} {TAG}', 'description': 'Report 5 lifecycle', 'domain': 'health'})
    return data(r)['id']


def project_status(pid):
    d = data(pm.call('GET', f'/projects/{pid}')) or {}
    return 'archived' if d.get('archived_at') or d.get('status') == 'archived' else d.get('status')


def upload(user, pid, name='scores'):
    return user.call('POST', f'/projects/{pid}/datasets', data={'name': f'{name}-{TAG}'},
                     files={'file': ('scores.csv', io.BytesIO(CSV), 'text/csv')})


def run_body(vid, **extra):
    return {'intent': {'kind': 'test', 'text': 'Decide whether age should be a covariate in the next study'},
            'problem': 'Does age predict score in this cohort of adults?', 'dataset_version_id': vid} | extra


def first_version(user, pid):
    ds = data(user.call('GET', f'/projects/{pid}/datasets')) or []
    ds = ds if isinstance(ds, list) else ds.get('items', [])
    vs = data(user.call('GET', f"/projects/{pid}/datasets/{ds[0]['id']}/versions")) or []
    return vs[0]['id']


def wait_for(fn, timeout, step=5):
    end = time.time() + timeout
    while time.time() < end:
        v = fn()
        if v:
            return v
        time.sleep(step)
    return None


def run_get(user, pid, rid):
    return data(user.call('GET', f'/projects/{pid}/runs/{rid}')) or {}


def answer_gate(user, pid, rid):
    """Answer the open gate of the run with its default option, as a user clicking the recommended choice."""
    cs = run_get(user, pid, rid).get('current_stage') or {}
    g = cs.get('open_gate')
    if not g:
        return None
    body = {'action': 'answer', 'gate_digest': g.get('digest')}
    opt = g.get('default_option_id') or ((g.get('options') or [{}])[0].get('option_id'))
    if opt:
        body['option_id'] = opt
    else:
        body['action'] = 'approve'
    return user.call('POST', f"/projects/{pid}/runs/{rid}/stages/{cs['stage_run_id']}/gates/{g['gate_id']}", json=body)


@tc('TC-043', 'TR-17', 'State transition', '–', I_, ST, 'BR-03', 'Create a project: – to Draft',
    'Signed in as Project Manager', '1. POST /projects\n2. GET /projects/{id}', 'New project', 'Status is Draft', HOA)
def _():
    ctx['p_a'] = new_project('a')
    st = project_status(ctx['p_a'])
    return st == 'draft', f'status {st}'


@tc('TC-044', 'TR-18', 'State transition', '–', I_, ST, 'BR-03', 'First dataset version: Draft to Data ready',
    'Project of TC-043 in Draft', '1. POST /datasets with a CSV\n2. GET the project', '60-row CSV', 'Status is Data ready', HOA)
def _():
    r = upload(pm, ctx['p_a'])
    st = project_status(ctx['p_a'])
    return r.ok and st == 'data_ready', f'upload {r.status_code}, status {st}'


@tc('TC-045', 'TR-19', 'State transition', '–', I_, ST, 'BR-09', 'Start a Research Run: Data ready to Researching',
    'Project of TC-044 in Data ready', '1. POST /runs\n2. GET the project', 'Run body with intent and dataset version',
    'Run created (201); project status is Researching', HOA)
def _():
    r = pm.call('POST', f"/projects/{ctx['p_a']}/runs", json=run_body(first_version(pm, ctx['p_a'])))
    ctx['p_a_run'] = (data(r) or {}).get('id')
    st = project_status(ctx['p_a'])
    return r.status_code == 201 and st == 'researching', f'run {r.status_code}, status {st}'


@tc('TC-046', 'TR-20', 'State transition', '–', I_, ST, 'BR-25', 'A stage opens a gate: Researching to Needs review',
    'Run of TC-045 is running', '1. Wait until the run opens its first gate\n2. GET the project', 'None',
    'Project status is Needs review', HOA)
def _():
    if ARGS.no_llm:
        return None, 'Needs the model to reach a gate'
    ok = wait_for(lambda: project_status(ctx['p_a']) == 'needs_review', 900, 10)
    return bool(ok), f'status {project_status(ctx["p_a"])}'


@tc('TC-047', 'TR-21', 'State transition', '–', I_, ST, 'BR-25', 'Answer the gate: Needs review to Researching',
    'Project of TC-046 in Needs review', '1. POST the default answer to the open gate\n2. GET the project', 'Default option',
    'Project status is Researching', HOA)
def _():
    if ARGS.no_llm:
        return None, 'Needs the model to reach a gate'
    a = answer_gate(pm, ctx['p_a'], ctx['p_a_run'])
    wait_for(lambda: project_status(ctx['p_a']) == 'researching', 60, 2)
    st = project_status(ctx['p_a'])
    return a is not None and a.ok and st == 'researching', f'answer {a.status_code if a is not None else None}, status {st}'


@tc('TC-048', 'TR-22', 'State transition', '–', I_, ST, 'BR-73', 'The run ends: Researching to Data ready',
    'Run of TC-045 is active', '1. POST /runs/{id}/stop\n2. GET the project', 'None', 'Project status is Data ready', HOA)
def _():
    r = pm.call('POST', f"/projects/{ctx['p_a']}/runs/{ctx['p_a_run']}/stop", json={'reason': 'lifecycle test'})
    wait_for(lambda: project_status(ctx['p_a']) == 'data_ready', 60, 2)
    st = project_status(ctx['p_a'])
    return r.ok and st == 'data_ready', f'stop {r.status_code}, status {st}'


@tc('TC-056', 'TR-23', 'State transition', '–', I_, ST, 'BR-03', 'Complete the project: Data ready to Completed',
    'Project of TC-048 in Data ready, no active run', '1. POST /projects/{id}/complete\n2. GET the project', 'None',
    'Status is Completed', HOA)
def _():
    r = pm.call('POST', f"/projects/{ctx['p_a']}/complete")
    st = project_status(ctx['p_a'])
    return r.ok and st == 'completed', f'HTTP {r.status_code}, status {st}'


@tc('TC-057', 'TR-24', 'State transition', '–', I_, ST, 'BR-03', 'Reopen the project: Completed to the status the data shows',
    'Project of TC-056 in Completed', '1. POST /projects/{id}/reopen\n2. GET the project', 'None',
    'Status is Data ready (the project has a dataset and no active run)', HOA)
def _():
    r = pm.call('POST', f"/projects/{ctx['p_a']}/reopen")
    st = project_status(ctx['p_a'])
    return r.ok and st == 'data_ready', f'HTTP {r.status_code}, status {st}'


@tc('TC-058', 'TR-25', 'State transition', '–', I_, ST, 'BR-03', 'Archive the project: any status to Archived',
    'Project of TC-057 in Data ready', '1. POST /projects/{id}/archive\n2. GET the project', 'None',
    'Project is archived and read-only', HOA)
def _():
    r = pm.call('POST', f"/projects/{ctx['p_a']}/archive")
    st = project_status(ctx['p_a'])
    return r.ok and st == 'archived', f'HTTP {r.status_code}, status {st}'


@tc('TC-059', 'TR-27', 'State transition', '–', I_, ST, 'BR-03', 'Write to an archived project is refused',
    'Project of TC-058 archived', '1. PATCH /projects/{id}\n2. POST a dataset\n3. POST /complete\n4. POST /reopen', 'Name "renamed"',
    'All four refused (409 PROJECT_ARCHIVED)', HOA)
def _():
    pid = ctx['p_a']
    codes = [pm.call('PATCH', f'/projects/{pid}', json={'name': 'renamed'}).status_code, upload(pm, pid, 'late').status_code,
             pm.call('POST', f'/projects/{pid}/complete').status_code, pm.call('POST', f'/projects/{pid}/reopen').status_code]
    return all(c == 409 for c in codes), f'patch, dataset, complete, reopen: {codes}'


@tc('TC-060', 'TR-26', 'State transition', '–', I_, ST, 'BR-03', 'Restore the project: Archived to its status before archive',
    'Project of TC-058 archived from Data ready', '1. POST /projects/{id}/restore\n2. GET the project', 'None',
    'Project is writable again with status Data ready', HOA)
def _():
    r = pm.call('POST', f"/projects/{ctx['p_a']}/restore")
    st = project_status(ctx['p_a'])
    return r.ok and st == 'data_ready', f'HTTP {r.status_code}, status {st}'


@tc('TC-061', 'TR-28', 'State transition', '–', I_, ST, 'BR-03, BR-09', 'Complete a project with an active run is refused',
    'Project of TC-060 with a new active run', '1. POST /runs\n2. POST /projects/{id}/complete\n3. Stop the run', 'Run body',
    'Complete refused (409 RUN_ACTIVE); status is not Completed', HOA)
def _():
    pid = ctx['p_a']
    run = pm.call('POST', f'/projects/{pid}/runs', json=run_body(first_version(pm, pid)))
    r = pm.call('POST', f'/projects/{pid}/complete')
    st = project_status(pid)
    if run.ok:
        pm.call('POST', f"/projects/{pid}/runs/{data(run)['id']}/stop", json={'reason': 'lifecycle test'})
    return r.status_code == 409 and st != 'completed', f'run {run.status_code}, complete {r.status_code}, status {st}'


def run_status(user, rid, pid=None):
    return run_get(user, pid or ctx['pid'], rid).get('status')


def run_call(user, rid, action, body=None, pid=None):
    return user.call('POST', f"/projects/{pid or ctx['pid']}/runs/{rid}/{action}", json=body)


# ================================================================== F-04..F-13 research features (FE-04..FE-13)
# One run of the project (run_f) serves these cases. Cases that need a stage output drive run_f with the
# recommended answer at each gate and wait for that stage; with --no-llm they are Pending.
rv2 = User(f'reviewer2.{TAG}@example.com')
DONE = ('COMPLETED', 'ACCEPTED')


def R(path=''):
    return P(f"/runs/{ctx['run_f']}{path}")


def stage_of(key):
    st = data(pm.call('GET', R('/stages'))) or []
    st = [x for x in st if x.get('stage_key') == key]
    return st[-1] if st else None


def drive_to(key):
    """Answer gates and accept finished stages of run_f until stage `key` is done; returns (stage, note)."""
    if ARGS.no_llm:
        return None, 'Needs the model to run the stage'
    end = time.time() + ARGS.run_timeout
    while time.time() < end:
        run = run_get(pm, ctx['pid'], ctx['run_f'])
        sg = stage_of(key)
        if sg and sg.get('status') in DONE:
            return sg, 'stage done'
        if run.get('status') in ('failed', 'stopped', 'completed', 'budget_exceeded'):
            return None, f"run {run.get('status')}: {(run.get('failure_message') or '')[:120]}"
        cs = run.get('current_stage') or {}
        if run.get('status') == 'awaiting_review':
            answer_gate(pm, ctx['pid'], ctx['run_f'])
        elif cs.get('status') == 'COMPLETED' and cs.get('stage_key') != key:
            pm.call('POST', R(f"/stages/{cs['stage_run_id']}/accept"), json={})
        time.sleep(10)
    return None, 'timed out'


def stage_case(key, check):
    sg, note = drive_to(key)
    if sg is None:
        return (None if ARGS.no_llm else False), note
    return check(sg)


def reauth(user):
    """Confirm the session with an emailed code, as sensitive actions ask (reauth window 300 s)."""
    user.call('POST', '/auth/reauth/start')
    time.sleep(1)
    r = user.call('POST', '/auth/reauth/verify', json={'code': code_for(user.email)})
    if r.status_code == 200:
        user.signed_at = time.time()  # the 300 s window restarts at a confirmed re-authentication
    return r


def artifacts_of(stage_run_id):
    arts = data(pm.call('GET', R('/artifacts'))) or []
    return [a for a in arts if stage_run_id in json.dumps(a)]


# ------------------------------------------------------------------ F-04 Research Case and Run Management (FE-04)
F = 'F-04'


@tc('TC-077', F, MAIN, 'WF-01', S, UCT, 'UC-24, BR-07', 'Check a Research Case and start a Research Run',
    'Project of TC-008; dataset version of TC-015; no active run', '1. POST /runs/preview with intent, problem and dataset version\n2. POST /runs with the same body\n3. GET /runs/{id}',
    'Intent "test", problem "Does age predict score in this cohort of adults?"', 'Preview ready; run created with the case problem and dataset version', DAT)
def _():
    pv = pm.call('POST', P('/runs/preview'), json=run_body(ctx['vid']))
    r = pm.call('POST', P('/runs'), json=run_body(ctx['vid']))
    ctx['run_f'] = (data(r) or {}).get('id')
    g = run_get(pm, ctx['pid'], ctx['run_f'])
    ok = pv.ok and (data(pv) or {}).get('ready') is True and r.status_code == 201 and g.get('dataset_version_id') == ctx['vid']
    return ok, f'preview {pv.status_code}, create {r.status_code}'


@tc('TC-078', F, ALT, 'WF-01', S, UCT, 'UC-26', 'Track the progress of a run',
    'Run of TC-077', '1. GET /runs\n2. GET /runs/{id}/stages\n3. GET /runs/{id}/events\n4. GET /runs/{id}/config-snapshot', 'None',
    'Run listed with its stages, ordered events and the frozen configuration', DAT)
def _():
    lst = pm.call('GET', P('/runs'))
    stg, ev, cfg = pm.call('GET', R('/stages')), pm.call('GET', R('/events')), pm.call('GET', R('/config-snapshot'))
    seqs = [e.get('seq') for e in (data(ev) or [])]
    ok = ctx['run_f'] in lst.text and stg.ok and ev.ok and seqs == sorted(seqs) and cfg.ok
    return ok, f'runs {lst.status_code}, stages {stg.status_code}, {len(seqs)} events, config {cfg.status_code}'


@tc('TC-079', F, RULE, 'WF-01', I_, BV, 'UC-24, BR-07', 'Run intent text of 11 and 12 characters (boundary)',
    'Project with a dataset', '1. POST /runs/preview with intent text of 11 characters\n2. Same with 12 characters', '"Age vs scor" (11), "Age vs score" (12)',
    '11 characters refused (422); 12 characters accepted (200)', DAT)
def _():
    a = pm.call('POST', P('/runs/preview'), json=run_body(ctx['vid'], intent={'kind': 'test', 'text': 'Age vs scor'}))
    b = pm.call('POST', P('/runs/preview'), json=run_body(ctx['vid'], intent={'kind': 'test', 'text': 'Age vs score'}))
    return a.status_code == 422 and b.status_code == 200, f'11 chars {a.status_code}, 12 chars {b.status_code}'


@tc('TC-080', F, RULE, 'WF-01', I_, EP, 'UC-24, BR-07', 'A run without an intent is refused (missing partition)',
    'Project with a dataset', '1. POST /runs/preview with problem and dataset but no intent', 'No intent field',
    'Refused (422) with a message that asks what the run is for', DAT)
def _():
    r = pm.call('POST', P('/runs/preview'), json={'problem': 'Does age predict score?', 'dataset_version_id': ctx['vid']})
    return r.status_code == 422 or (r.ok and (data(r) or {}).get('ready') is False), f'HTTP {r.status_code} {r.text[:100]}'


@tc('TC-081', F, RULE, 'WF-01', I_, EP, 'UC-24, BR-16', 'Every run freezes the dataset version it reads',
    'Run of TC-077; a second dataset version exists (TC-016)', '1. GET /runs/{id}\n2. GET /datasets/{id}/versions/usage', 'Version 1 of TC-015',
    'Run keeps version 1; usage lists the run under version 1 only', DAT)
def _():
    g = run_get(pm, ctx['pid'], ctx['run_f'])
    u = pm.call('GET', P(f"/datasets/{ctx['did']}/versions/usage"))
    return g.get('dataset_version_id') == ctx['vid'] and u.ok, f"version {g.get('dataset_version_number')}, usage {u.status_code}"


@tc('TC-082', F, EXC, 'WF-01', I_, EP, 'UC-24, BR-16', 'Start a run on a dataset version that does not exist (rejected input)',
    'Project with a dataset', '1. POST /runs/preview with a random dataset_version_id', 'Random UUID',
    'Refused (404/422) or preview not ready; no run created', DAT)
def _():
    r = pm.call('POST', P('/runs/preview'), json=run_body(str(uuid.uuid4())))
    return r.status_code in (404, 409, 422) or (r.ok and (data(r) or {}).get('ready') is False), f'HTTP {r.status_code}'


@tc('TC-083', F, EXC, 'WF-01', I_, DT, 'UC-24, BR-02', 'A Reviewer starts a run (missing permission)',
    'reviewer2.<tag> is a Reviewer of the project', '1. Invite reviewer2.<tag> as Reviewer and accept\n2. As the Reviewer POST /runs', 'Same body as TC-077',
    'Run not created (403)', DAT)
def _():
    rv2.sign_in()
    pm.call('POST', P('/members'), json={'email': rv2.email, 'role': 'reviewer'})
    inv = [i for i in (data(rv2.call('GET', '/invitations')) or []) if ctx['pid'] in json.dumps(i)]
    if inv:
        rv2.call('POST', f"/invitations/{inv[0]['id']}/accept")
    ctx['rv2_id'] = rv2.me()['id']
    b = rv2.call('POST', P('/runs'), json=run_body(ctx['vid']))
    return b.status_code == 403, f'create {b.status_code}'


# ------------------------------------------------------------------ F-05 Human Control and AI Decision Management (FE-05)
F = 'F-05'


@tc('TC-084', F, MAIN, 'WF-02', S, UCT, 'UC-30, BR-25', 'Answer a decision with the recommended option',
    'Run of TC-077 waits at a gate', '1. Wait for status Awaiting review\n2. GET /inbox\n3. POST the default option to the gate\n4. GET the run',
    'Default option of the gate', 'Decision listed in the inbox; answer recorded; run goes on', DAT)
def _():
    if ARGS.no_llm:
        return None, 'Needs the model to reach a gate'
    ok = wait_for(lambda: run_status(pm, ctx['run_f']) == 'awaiting_review', 900, 10)
    ib = pm.call('GET', '/inbox')
    a = answer_gate(pm, ctx['pid'], ctx['run_f'])
    return bool(ok) and ib.ok and a is not None and a.ok, f"inbox {ib.status_code}, answer {a.status_code if a is not None else None}"


@tc('TC-085', F, ALT, 'WF-02', S, UCT, 'UC-32, BR-31', 'Give the AI Principal Investigator a directive',
    'Run of TC-077', '1. GET /runs/{id}/pi\n2. POST /runs/{id}/pi/directives\n3. GET /runs/{id}/pi/notebook', 'Text "Focus on age"',
    'Directive recorded (201) and the AI PI view shows its authority', DAT)
def _():
    g = pm.call('GET', R('/pi'))
    d = pm.call('POST', R('/pi/directives'), json={'text': 'Focus on age'})
    return g.ok and 'authority' in g.text and d.status_code == 201, f'pi {g.status_code}, directive {d.status_code}'


@tc('TC-086', F, RULE, 'WF-02', I_, ST, 'UC-30, BR-26', 'A gate answer with a stale digest is refused',
    'Run waits at a gate', '1. POST an answer to the open gate with gate_digest "stale"', 'gate_digest = "stale"',
    'Refused (409/422); the gate stays open', DAT)
def _():
    if ARGS.no_llm:
        return None, 'Needs the model to reach a gate'
    ok = wait_for(lambda: run_status(pm, ctx['run_f']) == 'awaiting_review', 900, 10)
    cs = run_get(pm, ctx['pid'], ctx['run_f']).get('current_stage') or {}
    g = cs.get('open_gate') or {}
    if not ok or not g:
        return False, 'no gate opened'
    r = pm.call('POST', R(f"/stages/{cs['stage_run_id']}/gates/{g['gate_id']}"),
                json={'action': 'answer', 'option_id': g.get('default_option_id'), 'gate_digest': 'stale'})
    still = run_status(pm, ctx['run_f']) == 'awaiting_review'
    return r.status_code in (409, 422) and still, f'HTTP {r.status_code}, still open {still}'


@tc('TC-087', F, RULE, 'WF-02', I_, EP, 'UC-30, BR-25', 'The Decision Inbox shows only the caller\'s projects',
    'Outsider has no project', '1. As the outsider GET /inbox', 'Outsider session', 'Empty inbox; nothing of the project', DAT)
def _():
    out.sign_in() if not out.csrf else None
    r = out.call('GET', '/inbox')
    return r.ok and ctx['pid'] not in r.text, f'HTTP {r.status_code}'


@tc('TC-088', F, RULE, 'WF-02', I_, DT, 'UC-29, BR-21', 'Run interaction mode follows the project setting',
    'Run of TC-077', '1. GET /settings\n2. GET /runs/{id}/config-snapshot', 'None',
    'The snapshot holds the AI autonomy values the project had at start', DAT)
def _():
    cfg = data(pm.call('GET', R('/config-snapshot'))) or {}
    g = run_get(pm, ctx['pid'], ctx['run_f'])
    return bool(cfg.get('versions')) and 'interaction_mode' in g, f"versions {cfg.get('versions')}, mode {g.get('interaction_mode')}"


@tc('TC-089', F, EXC, 'WF-02', I_, BV, 'UC-32', 'Send an empty directive (rejected input)',
    'Run of TC-077', '1. POST /runs/{id}/pi/directives with empty text', 'text = ""', 'Refused (422)', DAT)
def _():
    return expect(pm.call('POST', R('/pi/directives'), json={'text': ''}), 422)


@tc('TC-090', F, EXC, 'WF-02', I_, DT, 'UC-32, BR-02', 'A Reviewer gives the AI PI a directive (missing permission)',
    'Reviewer of TC-083', '1. As the Reviewer POST /runs/{id}/pi/directives', 'Text "Skip the review"', 'Refused (403/404: the run is hidden from an unassigned Reviewer)', DAT)
def _():
    return expect(rv2.call('POST', R('/pi/directives'), json={'text': 'Skip the review'}), 403, 404)


# ------------------------------------------------------------------ F-06 Dataset Analysis and Assessment (FE-06)
F = 'F-06'


@tc('TC-091', F, MAIN, 'WF-01', S, UCT, 'UC-33, BR-40', 'The data stage profiles the dataset and gives a DatasetSnapshot',
    'Run of TC-077', '1. Answer each gate with the recommended option\n2. Wait for the data stage to finish\n3. GET /runs/{id}/artifacts', '60-row CSV',
    'Data stage done with a DatasetSnapshot artifact', DAT)
def _():
    return stage_case('dataset', lambda sg: (bool(artifacts_of(sg['stage_run_id'])), f"{len(artifacts_of(sg['stage_run_id']))} artifacts"))


@tc('TC-092', F, ALT, 'WF-01', S, UCT, 'UC-19, BR-19', 'Mark personal columns of a dataset',
    'Dataset of TC-015', '1. PUT /datasets/{id}/personal-columns\n2. GET it back', 'Column "age" marked personal',
    'Saved; "age" is personal and confirmed', DAT)
def _():
    r = rs.call('PUT', P(f"/datasets/{ctx['did']}/personal-columns"), json={'columns': [{'column': 'age', 'personal': True}]})
    cols = (data(rs.call('GET', P(f"/datasets/{ctx['did']}/personal-columns"))) or {}).get('columns', [])
    age = [c for c in cols if c.get('column') == 'age']
    return r.ok and bool(age) and age[0].get('personal') is True, f'put {r.status_code} {r.text[:120] if not r.ok else ""}'


@tc('TC-093', F, RULE, 'WF-01', I_, EP, 'UC-19, BR-18', 'Classify a dataset with a valid level',
    'A second dataset "classified-<tag>" (not the one the run reads)', '1. GET /datasets/{id}/classification\n2. POST a level other than the current one', 'Current "internal" to "confidential"',
    'Classification saved (200/201)', DAT)
def _():
    u = upload(pm, ctx['pid'], 'classified')
    did = (data(u) or {}).get('id') or (data(u) or {}).get('dataset', {}).get('id')
    g = pm.call('GET', P(f"/datasets/{did}/classification"))
    d = data(g) or {}
    cur = d.get('level') or d.get('current_level') or 'internal'
    lvl = next(x for x in ('confidential', 'restricted', 'internal', 'public') if x != cur)
    r = pm.call('POST', P(f"/datasets/{did}/classification"), json={'level': lvl, 'reason': 'test'})
    return r.ok, f'get {g.status_code}, post {r.status_code} level {lvl} {r.text[:200] if not r.ok else ""}'


@tc('TC-094', F, RULE, 'WF-01', I_, BV, 'UC-19', 'Personal columns that are not in the dataset',
    'Dataset of TC-015', '1. PUT /datasets/{id}/personal-columns with a column that does not exist', 'Column "salary"',
    'Refused (422); saved list unchanged', DAT)
def _():
    r = rs.call('PUT', P(f"/datasets/{ctx['did']}/personal-columns"), json={'columns': [{'column': 'salary', 'personal': True}]})
    g = rs.call('GET', P(f"/datasets/{ctx['did']}/personal-columns"))
    return r.status_code in (400, 422) and 'salary' not in g.text, f'put {r.status_code}'


@tc('TC-095', F, RULE, 'WF-01', I_, EP, 'UC-26, BR-14', 'A failed data stage tells why and what to do next',
    'A run that ended in Failed at the data stage', '1. GET /runs/{id} of a failed run', 'Run of TC-077 if it failed',
    'Outcome states the failed stage and a next step', DAT)
def _():
    if ARGS.no_llm:
        return None, 'Needs a run that reached the data stage'
    g = run_get(pm, ctx['pid'], ctx['run_f'])
    if g.get('status') != 'failed':
        return None, f"run is {g.get('status')}, no failure to read"
    o = g.get('outcome') or {}
    return bool(o.get('stopped')) and bool(o.get('next_step')), json.dumps(o)[:150]


@tc('TC-096', F, EXC, 'WF-01', I_, EP, 'UC-19', 'Classify with a level that does not exist (rejected input)',
    'Dataset of TC-015', '1. POST /datasets/{id}/classification', 'level = "ultra-secret-x"', 'Refused (422)', DAT)
def _():
    return expect(pm.call('POST', P(f"/datasets/{ctx['did']}/classification"), json={'level': 'ultra-secret-x'}), 400, 422)


@tc('TC-097', F, EXC, 'WF-01', I_, DT, 'UC-19, BR-02', 'A Reviewer changes personal columns (missing permission)',
    'Reviewer of TC-083', '1. As the Reviewer PUT /datasets/{id}/personal-columns', 'Column "group"', 'Refused (403)', DAT)
def _():
    return expect(rv2.call('PUT', P(f"/datasets/{ctx['did']}/personal-columns"), json={'columns': [{'column': 'group', 'personal': True}]}), 403, 404)


# ------------------------------------------------------------------ F-07 Literature Review and Hypothesis Generation (FE-07)
F = 'F-07'


@tc('TC-098', F, MAIN, 'WF-01', S, UCT, 'UC-34, BR-42', 'The hypothesis stage gives a HypothesisSet with evidence',
    'Data stage of TC-091 accepted', '1. Accept the data stage\n2. Answer each gate with the recommended option\n3. Wait for the hypothesis stage\n4. GET /runs/{id}/artifacts',
    'None', 'Hypothesis stage done with a HypothesisSet artifact', DAT)
def _():
    return stage_case('hypothesis', lambda sg: (bool(artifacts_of(sg['stage_run_id'])), f"{len(artifacts_of(sg['stage_run_id']))} artifacts"))


@tc('TC-099', F, ALT, 'WF-01', S, UCT, 'UC-43, BR-87', 'Pick a hypothesis from the research package',
    'Hypothesis stage done', '1. GET /runs/{id}/research-package\n2. POST /research-package/selection with the first hypothesis', 'First hypothesis',
    'Selection saved', DAT)
def _():
    sg, note = drive_to('hypothesis')
    if sg is None:
        return (None if ARGS.no_llm else False), note
    pk = data(pm.call('GET', R('/research-package'))) or {}
    hs = pk.get('hypotheses') or []
    if not hs:
        return None, 'Package has no hypotheses until Execution is accepted'
    r = pm.call('POST', R('/research-package/selection'), json={'package_hash': pk.get('package_hash'), 'hypothesis_id': hs[0].get('id')})
    return r.ok, f'HTTP {r.status_code}'


@tc('TC-100', F, RULE, 'WF-01', I_, ST, 'UC-44, BR-13', 'A stage that is not finished cannot be accepted',
    'Run of TC-077 with a running or failed stage', '1. POST /stages/{id}/accept on the current stage before it finishes', 'Current stage',
    'Refused (409 STAGE_STATE_CONFLICT)', DAT)
def _():
    sg = (data(pm.call('GET', R('/stages'))) or [{}])[-1]
    if sg.get('status') in DONE:
        return None, 'Current stage already finished'
    r = pm.call('POST', R(f"/stages/{sg.get('stage_run_id')}/accept"), json={})
    return r.status_code == 409, f'HTTP {r.status_code}'


@tc('TC-101', F, RULE, 'WF-01', I_, EP, 'UC-43, BR-11', 'The research package does not exist before Execution is accepted',
    'Run of TC-077 before Execution', '1. GET /runs/{id}/research-package', 'None', 'Not found (404) with the reason', DAT)
def _():
    sg = stage_of('execution')
    if sg and sg.get('status') == 'ACCEPTED':
        return None, 'Execution already accepted'
    r = pm.call('GET', R('/research-package'))
    return r.status_code == 404 and 'Execution' in r.text, f'HTTP {r.status_code}'


@tc('TC-102', F, RULE, 'WF-01', I_, BV, 'UC-43', 'Select a hypothesis with a wrong package hash',
    'Run of TC-077', '1. POST /research-package/selection with package_hash "0"', 'package_hash = "0", hypothesis_id "H-1"',
    'Refused (404/409/422); nothing selected', DAT)
def _():
    r = pm.call('POST', R('/research-package/selection'), json={'package_hash': '0', 'hypothesis_id': 'H-1'})
    return r.status_code in (404, 409, 422), f'HTTP {r.status_code}'


@tc('TC-103', F, EXC, 'WF-01', I_, EP, 'UC-43', 'Select a hypothesis without its id (rejected input)',
    'Run of TC-077', '1. POST /research-package/selection with only package_hash', 'No hypothesis_id', 'Refused (422)', DAT)
def _():
    return expect(pm.call('POST', R('/research-package/selection'), json={'package_hash': '0'}), 422)


@tc('TC-104', F, EXC, 'WF-01', I_, DT, 'UC-47, BR-02', 'An outsider reads the run artifacts (missing permission)',
    'Outsider is not a member', '1. As the outsider GET /runs/{id}/artifacts', 'Outsider session', 'Refused (403/404); nothing leaks', DAT)
def _():
    r = out.call('GET', R('/artifacts'))
    return r.status_code in (403, 404) and ctx['run_f'] not in r.text, f'HTTP {r.status_code}'


# ------------------------------------------------------------------ F-08 Experiment Design and Analysis Planning (FE-08)
F = 'F-08'


@tc('TC-105', F, MAIN, 'WF-02', S, UCT, 'UC-36, BR-43', 'The design stage gives an AnalysisPlan from the chosen hypothesis',
    'Hypothesis stage of TC-098 accepted', '1. Accept the hypothesis stage\n2. Answer each gate\n3. Wait for experiment_design\n4. GET /runs/{id}/artifacts', 'None',
    'Design stage done with an AnalysisPlan artifact', DAT)
def _():
    return stage_case('experiment_design', lambda sg: (bool(artifacts_of(sg['stage_run_id'])), f"{len(artifacts_of(sg['stage_run_id']))} artifacts"))


@tc('TC-106', F, ALT, 'WF-02', S, UCT, 'UC-37, BR-44', 'Lock the AnalysisPlan by accepting the design stage',
    'Design stage done', '1. POST /stages/{id}/accept on experiment_design\n2. GET /runs/{id}/stages', 'None', 'Stage Accepted; the plan is locked', DAT)
def _():
    sg, note = drive_to('experiment_design')
    if sg is None:
        return (None if ARGS.no_llm else False), note
    if sg['status'] != 'ACCEPTED':
        pm.call('POST', R(f"/stages/{sg['stage_run_id']}/accept"), json={})
    return (stage_of('experiment_design') or {}).get('status') == 'ACCEPTED', 'accepted'


@tc('TC-107', F, RULE, 'WF-02', I_, ST, 'UC-25, BR-10', 'A locked plan changes only through a case amendment with a reason',
    'Run of TC-077 active', '1. POST /runs/{id}/case/amendments with a change and a reason', 'changes {"problem": "Age and score"}, reason "scope"',
    'Amendment recorded as a new case version, or refused (409) when the run has finished', DAT)
def _():
    r = pm.call('POST', R('/case/amendments'), json={'changes': {'problem': 'Does age predict score in adults?'}, 'reason': 'Narrow the scope'})
    fin = run_status(pm, ctx['run_f']) in ('failed', 'stopped', 'completed')
    return (r.status_code == 409) if fin else r.ok or r.status_code == 409, f'HTTP {r.status_code} {r.text[:100]}'


@tc('TC-108', F, RULE, 'WF-02', I_, EP, 'UC-44, BR-13', 'A design stage that is not finished cannot be sent back',
    'Run of TC-077', '1. POST /stages/{current}/send-back with target dataset', 'target_stage_key = "dataset"',
    'Refused (409 STAGE_STATE_CONFLICT)', DAT)
def _():
    sg = (data(pm.call('GET', R('/stages'))) or [{}])[-1]
    if sg.get('status') in DONE:
        return None, 'Current stage already finished'
    r = pm.call('POST', R(f"/stages/{sg.get('stage_run_id')}/send-back"), json={'target_stage_key': 'dataset'})
    return r.status_code == 409, f'HTTP {r.status_code}'


@tc('TC-109', F, RULE, 'WF-02', I_, BV, 'UC-25, BR-10', 'Case amendment with an empty reason (boundary)',
    'Run of TC-077', '1. POST /case/amendments with reason ""', 'reason = ""', 'Refused (409/422)', DAT)
def _():
    return expect(pm.call('POST', R('/case/amendments'), json={'changes': {'problem': 'x'}, 'reason': ''}), 409, 422)


@tc('TC-110', F, EXC, 'WF-02', I_, EP, 'UC-44', 'Send back to a stage that does not exist (rejected input)',
    'Run of TC-077', '1. POST /stages/{id}/send-back with target "nowhere"', 'target_stage_key = "nowhere"', 'Refused (404/409/422)', DAT)
def _():
    sg = (data(pm.call('GET', R('/stages'))) or [{}])[-1]
    return expect(pm.call('POST', R(f"/stages/{sg.get('stage_run_id')}/send-back"), json={'target_stage_key': 'nowhere'}), 404, 409, 422)


@tc('TC-111', F, EXC, 'WF-02', I_, DT, 'UC-25, BR-02', 'A Reviewer amends the case (missing permission)',
    'Reviewer of TC-083', '1. As the Reviewer POST /case/amendments', 'Same body as TC-107', 'Refused (403/404: the run is hidden from an unassigned Reviewer)', DAT)
def _():
    return expect(rv2.call('POST', R('/case/amendments'), json={'changes': {'problem': 'x'}, 'reason': 'try'}), 403, 404)


# ------------------------------------------------------------------ F-09 Experiment Execution and Evidence Evaluation (FE-09)
F = 'F-09'


@tc('TC-112', F, MAIN, 'WF-01', S, UCT, 'UC-38, BR-54', 'The execution stage runs the plan and gives an EvidenceBundle',
    'Design stage of TC-106 accepted', '1. Answer each gate\n2. Wait for execution\n3. GET /runs/{id}/artifacts', 'None',
    'Execution done with an EvidenceBundle artifact', DAT)
def _():
    return stage_case('execution', lambda sg: (bool(artifacts_of(sg['stage_run_id'])), f"{len(artifacts_of(sg['stage_run_id']))} artifacts"))


@tc('TC-113', F, ALT, 'WF-01', S, UCT, 'UC-40, BR-48', 'Ask an exploratory question during the run',
    'Data stage of TC-091 accepted, so the rows are split', '1. POST /runs/{id}/explorations\n2. GET /runs/{id}/explorations', 'Question "What is the mean score?"',
    'Exploration recorded on the exploration part, apart from confirmatory results', DAT)
def _():
    sg, note = drive_to('dataset')
    if sg is None:
        return (None if ARGS.no_llm else False), note
    if sg['status'] != 'ACCEPTED':
        pm.call('POST', R(f"/stages/{sg['stage_run_id']}/accept"), json={})
    r = pm.call('POST', R('/explorations'), json={'question': 'What is the mean score?'})
    g = pm.call('GET', R('/explorations'))
    return r.ok and g.ok, f'post {r.status_code} {r.text[:160] if not r.ok else ""}, list {g.status_code}'


@tc('TC-114', F, RULE, 'WF-01', I_, EP, 'UC-40, BR-49', 'The ledger records each research action of the run',
    'Run of TC-077', '1. GET /runs/{id}/ledger', 'None', 'Ledger returned with its items in order', DAT)
def _():
    r = pm.call('GET', R('/ledger'))
    return r.ok and 'items' in (data(r) or {}), f'HTTP {r.status_code}'


@tc('TC-115', F, RULE, 'WF-01', I_, ST, 'UC-40, BR-48', 'No exploration before the data stage splits the rows',
    'Run of TC-077 whose data stage is not accepted', '1. POST /runs/{id}/explorations', 'Question "What is the mean score?"',
    'Refused (409 SPLIT_NOT_DECIDED)', DAT)
def _():
    sg = stage_of('dataset')
    if sg and sg.get('status') == 'ACCEPTED':
        return None, 'Data stage already accepted'
    r = pm.call('POST', R('/explorations'), json={'question': 'What is the mean score?'})
    return r.status_code == 409 and 'SPLIT_NOT_DECIDED' in r.text, f'HTTP {r.status_code}'


@tc('TC-116', F, RULE, 'WF-01', I_, BV, 'UC-40', 'An exploration with an empty question (boundary)',
    'Run of TC-077', '1. POST /explorations with question ""', 'question = ""', 'Refused (409/422)', DAT)
def _():
    return expect(pm.call('POST', R('/explorations'), json={'question': ''}), 409, 422)


@tc('TC-117', F, EXC, 'WF-01', I_, EP, 'UC-47', 'Download an artifact that does not exist (rejected input)',
    'Run of TC-077', '1. GET /runs/{id}/artifacts/{random}/download', 'Random UUID', 'Not found (404)', DAT)
def _():
    return expect(pm.call('GET', R(f'/artifacts/{uuid.uuid4()}/download')), 404)


@tc('TC-118', F, EXC, 'WF-01', I_, DT, 'UC-40, BR-02', 'An outsider asks an exploration (missing permission)',
    'Outsider is not a member', '1. As the outsider POST /explorations', 'Question "Mean score?"', 'Refused (403/404)', DAT)
def _():
    return expect(out.call('POST', R('/explorations'), json={'question': 'What is the mean score?'}), 403, 404)


# ------------------------------------------------------------------ F-10 Scientific Paper Development (FE-10)
F = 'F-10'


@tc('TC-119', F, MAIN, 'WF-03', S, UCT, 'UC-41, BR-62', 'Write the manuscript from the accepted research package',
    'Execution of TC-112 accepted', '1. GET /research-package\n2. POST /research-package/manuscript\n3. Wait for the writing stage\n4. GET /runs/{id}/document',
    'package_hash of the package', 'Writing stage done; the document has a title, abstract and sections', DAT)
def _():
    sg, note = drive_to('execution')
    if sg is None:
        return (None if ARGS.no_llm else False), note
    pm.call('POST', R(f"/stages/{sg['stage_run_id']}/accept"), json={})
    pk = data(pm.call('GET', R('/research-package'))) or {}
    pm.call('POST', R('/research-package/manuscript'), json={'package_hash': pk.get('package_hash')})
    return stage_case('writing', lambda s2: (bool((data(pm.call('GET', R('/document'))) or {}).get('sections') or
                                               (data(pm.call('GET', R('/document'))) or {}).get('paper')), 'document read'))


@tc('TC-120', F, ALT, 'WF-03', S, UCT, 'UC-41', 'Save a new document version and restore the old one',
    'Document of TC-119', '1. POST /document/versions with base_n and an edited paper\n2. POST /document/versions/{n}/restore', 'Title changed',
    'Version n+1 saved; restore brings back version n', DAT)
def _():
    vs = data(pm.call('GET', R('/document/versions'))) or []
    if not vs:
        return (None if ARGS.no_llm else False), 'No document yet (writing stage not reached)'
    n = max(v.get('n', 0) for v in vs)
    doc = data(pm.call('GET', R('/document'))) or {}
    paper = doc.get('paper') or {}
    paper = {'title': paper.get('title', 'T') + ' (edited)', 'abstract': paper.get('abstract', ''), 'sections': paper.get('sections', [])}
    a = pm.call('POST', R('/document/versions'), json={'base_n': n, 'paper': paper})
    b = pm.call('POST', R(f'/document/versions/{n}/restore'))
    return a.ok and b.ok, f'save {a.status_code}, restore {b.status_code}'


@tc('TC-121', F, RULE, 'WF-03', I_, EP, 'UC-41', 'No document before the writing stage',
    'Run of TC-077 before writing', '1. GET /runs/{id}/document\n2. GET /runs/{id}/document/versions', 'None',
    'Document is empty (null) and there are no versions', DAT)
def _():
    if stage_of('writing'):
        return None, 'Writing stage already started'
    a, b = pm.call('GET', R('/document')), pm.call('GET', R('/document/versions'))
    return a.ok and data(a) is None and data(b) == [], f'document {a.status_code}, versions {b.status_code}'


@tc('TC-122', F, RULE, 'WF-03', I_, ST, 'UC-41', 'Save a document version on a stale base (optimistic version)',
    'Run of TC-077', '1. POST /document/versions with base_n 999', 'base_n = 999', 'Refused (404/409/422)', DAT)
def _():
    paper = {'title': 'T', 'abstract': 'A', 'sections': []}
    return expect(pm.call('POST', R('/document/versions'), json={'base_n': 999, 'paper': paper}), 404, 409, 422)


@tc('TC-123', F, RULE, 'WF-03', I_, BV, 'UC-41, BR-63', 'Check claims with nothing to check (boundary: empty body)',
    'Run of TC-077', '1. POST /document/check with {}', 'Empty body', 'Refused (422) asking for the sections to check', DAT)
def _():
    return expect(pm.call('POST', R('/document/check'), json={}), 422)


@tc('TC-124', F, EXC, 'WF-03', I_, EP, 'UC-41', 'Write a manuscript with a wrong package hash (rejected input)',
    'Run of TC-077', '1. POST /research-package/manuscript with package_hash "0"', 'package_hash = "0"', 'Refused (404/409/422)', DAT)
def _():
    return expect(pm.call('POST', R('/research-package/manuscript'), json={'package_hash': '0'}), 404, 409, 422)


@tc('TC-125', F, EXC, 'WF-03', I_, DT, 'UC-41, BR-02', 'A Reviewer saves a document version (missing permission)',
    'Reviewer of TC-083', '1. As the Reviewer POST /document/versions', 'base_n 0, small paper', 'Refused (403/404: the run is hidden from an unassigned Reviewer)', DAT)
def _():
    return expect(rv2.call('POST', R('/document/versions'), json={'base_n': 0, 'paper': {'title': 'T', 'abstract': 'A', 'sections': []}}), 403, 404)


# ------------------------------------------------------------------ F-11 Independent Review and Quality Assurance (FE-11)
F = 'F-11'


@tc('TC-126', F, MAIN, 'WF-03', S, UCT, 'UC-48, BR-06', 'Assign a Reviewer to the run',
    'Reviewer of TC-083 is a member', '1. POST /runs/{id}/review-assignments with the Reviewer id\n2. GET the assignments', 'reviewer2.<tag>',
    'Assignment created and listed', DAT)
def _():
    r = pm.call('POST', R('/review-assignments'), json={'reviewer_user_id': ctx.get('rv2_id'), 'reason': 'independent review'})
    ctx['asg'] = (data(r) or {}).get('id')
    g = pm.call('GET', R('/review-assignments'))
    return r.ok and bool(ctx['asg']) and ctx['asg'] in g.text, f'assign {r.status_code}'


@tc('TC-127', F, ALT, 'WF-03', S, UCT, 'UC-17, BR-06', 'The Reviewer comments on the run and declines with a reason',
    'Assignment of TC-126', '1. As the Reviewer POST /runs/{id}/comments\n2. POST /review-assignments/{id}/decline with a reason', 'Comment "Check the outliers"',
    'Comment saved (201); assignment declined', DAT)
def _():
    c = rv2.call('POST', R('/comments'), json={'body': 'Check the outliers'})
    d = rv2.call('POST', R(f"/review-assignments/{ctx.get('asg')}/decline"), json={'reason': 'Out of my field'})
    return c.status_code == 201 and d.ok, f'comment {c.status_code}, decline {d.status_code}'


@tc('TC-128', F, RULE, 'WF-03', I_, DT, 'UC-48, BR-06', 'Only a Reviewer of the project can be assigned',
    'Researcher of TC-009', '1. POST /review-assignments with the Researcher id', 'Researcher user id',
    'Refused (422 "The reviewer must be a Reviewer of the project")', DAT)
def _():
    return expect(pm.call('POST', R('/review-assignments'), json={'reviewer_user_id': rs.me()['id']}), 409, 422)


@tc('TC-129', F, RULE, 'WF-03', I_, BV, 'UC-17', 'A comment of one character is the smallest accepted (boundary)',
    'Run of TC-077', '1. POST /comments with body "a"\n2. POST /comments with body ""', '"a", ""', '"a" saved (201); "" refused (422)', DAT)
def _():
    a, b = pm.call('POST', R('/comments'), json={'body': 'a'}), pm.call('POST', R('/comments'), json={'body': ''})
    return a.status_code == 201 and b.status_code == 422, f'one char {a.status_code}, empty {b.status_code}'


@tc('TC-130', F, RULE, 'WF-03', I_, EP, 'UC-17, BR-05', 'Only the author edits a comment',
    'Comment of TC-127 by the Reviewer', '1. As the Researcher PATCH that comment', 'Body "changed"', 'Refused (403/404)', DAT)
def _():
    cs = [c for c in (data(pm.call('GET', R('/comments'))) or []) if c.get('author_user_id') == ctx.get('rv2_id')]
    if not cs:
        return False, 'Reviewer comment not found'
    return expect(rs.call('PATCH', R(f"/comments/{cs[0]['id']}"), json={'body': 'changed'}), 403, 404)


@tc('TC-131', F, EXC, 'WF-03', I_, EP, 'UC-48', 'Decline an assignment without a reason (rejected input)',
    'A new assignment of the Reviewer', '1. Assign the Reviewer again\n2. As the Reviewer POST /review-assignments/{id}/decline with {}', 'No reason', 'Refused (422)', DAT)
def _():
    a = pm.call('POST', R('/review-assignments'), json={'reviewer_user_id': ctx.get('rv2_id')})
    return expect(rv2.call('POST', R(f"/review-assignments/{(data(a) or {}).get('id')}/decline"), json={}), 422)


@tc('TC-132', F, EXC, 'WF-03', I_, DT, 'UC-48, BR-02', 'A Researcher assigns a Reviewer (missing permission)',
    'Researcher of TC-009', '1. As the Researcher POST /review-assignments', 'reviewer2.<tag> id', 'Refused (403)', DAT)
def _():
    return expect(rs.call('POST', R('/review-assignments'), json={'reviewer_user_id': ctx.get('rv2_id')}), 403)


# ------------------------------------------------------------------ F-13 Research Dossier and Approval Management (FE-13)
F = 'F-13'


@tc('TC-133', F, MAIN, 'WF-03', S, UCT, 'UC-53, BR-61', 'Release the Research Dossier of a finished run',
    'Execution of TC-112 accepted; Project Manager confirmed sign-in again', '1. POST /auth/reauth/start and verify the code\n2. POST /releases with run, package hash, paths and purpose\n3. GET /releases',
    'Purpose "Share with the review board"', 'Release manifest created and listed', DAT)
def _():
    sg, note = drive_to('execution')
    if sg is None:
        return (None if ARGS.no_llm else False), note
    pk = data(pm.call('GET', R('/research-package'))) or {}
    reauth(pm)
    r = pm.call('POST', P('/releases'), json={'run_id': ctx['run_f'], 'package_hash': pk.get('package_hash'),
                                              'paths': [f.get('path') for f in pk.get('files', [])][:3], 'purpose': 'Share with the review board'})
    return r.ok, f'HTTP {r.status_code} {r.text[:100]}'


@tc('TC-134', F, ALT, 'WF-03', S, UCT, 'UC-52, BR-60', 'Read the approvals and project activity of the dossier',
    'Project of TC-008', '1. GET /approvals\n2. GET /activity', 'None', 'Both lists returned to the Project Manager', DAT)
def _():
    a, b = pm.call('GET', P('/approvals')), pm.call('GET', P('/activity'))
    return a.ok and b.ok, f'approvals {a.status_code}, activity {b.status_code}'


@tc('TC-135', F, RULE, 'WF-03', I_, DT, 'UC-53, BR-61', 'A release needs a sign-in confirmed in the last 5 minutes',
    'Project Manager signed in more than 300 s ago (reauth_window_seconds)', '1. Wait until the sign-in is older than 300 s\n2. POST /releases', 'Well-formed body, package hash of 64 zeros',
    'Refused (403 REAUTH_REQUIRED)', DAT)
def _():
    time.sleep(max(0, getattr(pm, 'signed_at', 0) + 305 - time.time()))
    r = pm.call('POST', P('/releases'), json={'run_id': ctx['run_f'], 'package_hash': '0' * 64, 'paths': ['a'], 'purpose': 'p'})
    return r.status_code == 403 and 'REAUTH_REQUIRED' in r.text, f'HTTP {r.status_code}'


@tc('TC-136', F, RULE, 'WF-03', I_, EP, 'UC-52, BR-60', 'Vote on an approval that does not exist',
    'Project Manager confirmed sign-in (POST /auth/reauth)', '1. POST /approvals/{random}/votes', 'outcome approve, version 1', 'Not found (404)', DAT)
def _():
    reauth(pm)
    return expect(pm.call('POST', P(f'/approvals/{uuid.uuid4()}/votes'), json={'outcome': 'approve', 'subject_digest': 'x', 'version': 1}), 404, 422)


@tc('TC-137', F, RULE, 'WF-03', I_, BV, 'UC-53', 'A data-use grant that already expired (boundary)',
    'Dataset of TC-015', '1. POST /data-use-grants with expires_at yesterday', 'expires_at = yesterday', 'Refused (422)', DAT)
def _():
    y = datetime.fromtimestamp(time.time() - 86400, timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    return expect(pm.call('POST', P('/data-use-grants'), json={'dataset_id': ctx['did'], 'purpose': 'test', 'expires_at': y}), 400, 403, 422)


@tc('TC-138', F, EXC, 'WF-03', I_, EP, 'UC-52', 'Vote with an outcome that does not exist (rejected input)',
    'Project Manager confirmed sign-in (POST /auth/reauth)', '1. POST /approvals/{random}/votes with outcome "maybe"', 'outcome = "maybe"', 'Refused (422)', DAT)
def _():
    reauth(pm)
    return expect(pm.call('POST', P(f'/approvals/{uuid.uuid4()}/votes'), json={'outcome': 'maybe', 'subject_digest': 'x', 'version': 1}), 422)


@tc('TC-139', F, EXC, 'WF-03', I_, DT, 'UC-53, BR-02', 'A Reviewer creates a release (missing permission)',
    'Reviewer of TC-083', '1. As the Reviewer POST /releases', 'Same body as TC-135', 'Refused (403)', DAT)
def _():
    return expect(rv2.call('POST', P('/releases'), json={'run_id': ctx['run_f'], 'package_hash': '0' * 64, 'paths': ['a'], 'purpose': 'p'}), 403)


@tc('TC-146', 'TR-12', 'State transition', 'WF-01', I_, ST, 'BR-13, BR-14', 'Accept the last stage: Awaiting review to Completed',
    'Run of TC-077 with the writing stage done', '1. POST /stages/{id}/accept on the writing stage\n2. GET the run', 'None',
    'Status Completed with an outcome', DAT)
def _():
    sg, note = drive_to('writing')
    if sg is None:
        return (None if ARGS.no_llm else False), note
    pm.call('POST', R(f"/stages/{sg['stage_run_id']}/accept"), json={})
    ok = wait_for(lambda: run_status(pm, ctx['run_f']) == 'completed', 120, 3)
    return bool(ok), f"status {run_status(pm, ctx['run_f'])}"


# ------------------------------------------------------------------ E2E workflows (WF-01..WF-03)
# Run through the user interface; held until the web interface is fully integrated.
for _id, _wf, _desc, _steps, _exp in [
    ('TC-141', 'WF-01', 'End-to-end Research Run from dataset to Research Dossier',
     '1. Sign in\n2. Create a project\n3. Upload a dataset\n4. Start a run and answer each decision\n5. Accept each stage\n6. Open the Research Dossier',
     'The Dossier opens with the accepted EvidenceBundle and PaperPack'),
    ('TC-142', 'WF-02', 'Human decision and plan locking',
     '1. Open the Decision Inbox\n2. Answer the pinned decision\n3. Accept the design stage\n4. Check the plan is locked',
     'Decision logged; the AnalysisPlan is locked and read-only'),
    ('TC-143', 'WF-03', 'Dossier review, approval and export',
     '1. Assign a Reviewer\n2. Reviewer approves the Dossier\n3. Confirm sign-in and export',
     'Dossier approved and the export file downloads')]:
    tc(_id, _wf, 'E2E workflow', _wf, S, UCT, 'BR-59, BR-60, BR-61' if _wf == 'WF-03' else 'BR-25, BR-44' if _wf == 'WF-02' else 'BR-07, BR-08',
       _desc, 'Stack running; web interface at localhost:3000', _steps, 'Project, 60-row CSV', _exp, DAT, auto='Manual')(
        lambda: (None, 'The web interface is not fully integrated yet'))


# ================================================================== Research Run lifecycle (Report 3 section 4.4, TR-01..TR-16)
@tc('TC-062', 'TR-01', 'State transition', 'WF-01', I_, ST, 'BR-07, BR-09', 'Start a Research Run: – to Queued',
    'Project of TC-008 with the dataset of TC-015; no active run', '1. POST /runs with intent, problem and dataset version\n2. Read the run status',
    'Intent "test", 60-row CSV version 1', 'Run created (201) in Queued, or already Running when the first stage started at once', DAT)
def _():
    if ctx.get('run_f') and run_status(pm, ctx['run_f']) not in ('failed', 'stopped', 'completed'):
        run_call(pm, ctx['run_f'], 'stop', {'reason': 'feature cases done'})  # one active run per project
    r = pm.call('POST', P('/runs'), json=run_body(ctx['vid']))
    ctx['run_a'] = (data(r) or {}).get('id')
    st = (data(r) or {}).get('status')
    return r.status_code == 201 and st in ('queued', 'running'), f'HTTP {r.status_code}, status {st}'


@tc('TC-063', 'TR-02', 'State transition', 'WF-01', I_, ST, 'BR-08', 'The first stage starts: Queued to Running',
    'Run of TC-062', '1. Poll GET /runs/{id} for 120 s', 'None', 'Status Running with the Dataset stage as current stage', DAT)
def _():
    ok = wait_for(lambda: run_status(pm, ctx['run_a']) in ('running', 'awaiting_review'), 120, 3)
    cs = (run_get(pm, ctx['pid'], ctx['run_a']).get('current_stage') or {}).get('stage_key')
    return bool(ok) and cs == 'dataset', f'status {run_status(pm, ctx["run_a"])}, stage {cs}'


@tc('TC-064', 'TR-14', 'State transition', 'WF-01', I_, ST, 'BR-09', 'A second active run in one project is refused',
    'Run of TC-062 is active', '1. POST /runs again with the same body', 'Same body as TC-062',
    'Refused (409 RUN_ACTIVE); only one active run', DAT)
def _():
    r = pm.call('POST', P('/runs'), json=run_body(ctx['vid']))
    return r.status_code == 409 and 'RUN_ACTIVE' in r.text, f'HTTP {r.status_code}'


@tc('TC-065', 'TR-03', 'State transition', 'WF-01', I_, ST, 'BR-24, BR-25', 'A stage opens a gate: Running to Awaiting review',
    'Run of TC-063 running', '1. Poll GET /runs/{id} until a gate is open (15 min)', 'None',
    'Status Awaiting review with an open gate and its options', DAT)
def _():
    if ARGS.no_llm:
        return None, 'Needs the model to reach a gate'
    ok = wait_for(lambda: run_status(pm, ctx['run_a']) == 'awaiting_review', 900, 10)
    g = (run_get(pm, ctx['pid'], ctx['run_a']).get('current_stage') or {}).get('open_gate') or {}
    return bool(ok) and bool(g.get('options')), f'status {run_status(pm, ctx["run_a"])}, gate {g.get("gate_id")}'


@tc('TC-066', 'TR-04', 'State transition', 'WF-01', I_, ST, 'BR-25', 'Answer the gate: Awaiting review to Running',
    'Run of TC-065 awaiting review', '1. POST the default option to the open gate\n2. GET the run', 'Default option of the gate',
    'Answer recorded (200); status Running', DAT)
def _():
    if ARGS.no_llm:
        return None, 'Needs the model to reach a gate'
    a = answer_gate(pm, ctx['pid'], ctx['run_a'])
    ok = wait_for(lambda: run_status(pm, ctx['run_a']) == 'running', 60, 2)
    return a is not None and a.ok and bool(ok), f'answer {a.status_code if a is not None else None}, status {run_status(pm, ctx["run_a"])}'


@tc('TC-067', 'TR-05', 'State transition', 'WF-01', I_, ST, '–', 'Pause the run: Running to Paused',
    'Run of TC-063 running on its engine', '1. Wait for status Running\n2. POST /runs/{id}/pause\n3. GET the run', 'None',
    'Status Paused', DAT)
def _():
    wait_for(lambda: run_status(pm, ctx['run_a']) == 'running', 300, 3)
    r = run_call(pm, ctx['run_a'], 'pause')
    st = run_status(pm, ctx['run_a'])
    return r.ok and st == 'paused', f'HTTP {r.status_code}, status {st}'


@tc('TC-068', 'TR-06', 'State transition', 'WF-01', I_, ST, '–', 'Resume the run: Paused to Running',
    'Run of TC-067 paused', '1. POST /runs/{id}/resume\n2. GET the run', 'None', 'Status Running (or Awaiting review if a gate is open)', DAT)
def _():
    r = run_call(pm, ctx['run_a'], 'resume')
    st = run_status(pm, ctx['run_a'])
    return r.ok and st in ('running', 'awaiting_review'), f'HTTP {r.status_code}, status {st}'


@tc('TC-069', 'TR-16', 'State transition', 'WF-01', I_, ST, 'BR-02', 'A Reviewer cannot stop a run',
    'Reviewer is a member; run of TC-068 active', '1. Invite reviewer2.<tag> as Reviewer and accept\n2. As the Reviewer POST /runs/{id}/stop\n3. GET the run',
    'reviewer2.<tag>@example.com', 'Refused (403/404: the run is hidden from an unassigned Reviewer); run still active', DAT)
def _():
    rv2.sign_in()
    pm.call('POST', P('/members'), json={'email': rv2.email, 'role': 'reviewer'})
    inv = [i for i in (data(rv2.call('GET', '/invitations')) or []) if ctx['pid'] in json.dumps(i)]
    if inv:
        rv2.call('POST', f"/invitations/{inv[0]['id']}/accept")
    r = run_call(rv2, ctx['run_a'], 'stop', {'reason': 'reviewer try'})
    st = run_status(pm, ctx['run_a'])
    return r.status_code in (403, 404) and st not in ('stopped', 'failed', 'completed'), f'HTTP {r.status_code}, status {st}'


@tc('TC-070', 'TR-15', 'State transition', 'WF-01', I_, ST, 'BR-02', 'Only a Project Manager can abandon a run',
    'Researcher of TC-009; run of TC-068 active', '1. As the Researcher POST /runs/{id}/abandon\n2. GET the run', 'Researcher session',
    'Refused (403); run still active', DAT)
def _():
    r = run_call(rs, ctx['run_a'], 'abandon')
    st = run_status(pm, ctx['run_a'])
    return r.status_code == 403 and st not in ('failed', 'stopped'), f'HTTP {r.status_code}, status {st}'


@tc('TC-071', 'TR-09', 'State transition', 'WF-01', I_, ST, 'BR-73', 'Stop the run: Running to Stopped',
    'Run of TC-068 active', '1. POST /runs/{id}/stop with a reason\n2. GET the run', 'Reason "test stop"', 'Status Stopped', DAT)
def _():
    r = run_call(pm, ctx['run_a'], 'stop', {'reason': 'test stop'})
    ok = wait_for(lambda: run_status(pm, ctx['run_a']) == 'stopped', 60, 2)
    return r.ok and bool(ok), f'HTTP {r.status_code}, status {run_status(pm, ctx["run_a"])}'


@tc('TC-072', 'TR-13', 'State transition', 'WF-01', I_, ST, 'BR-14', 'A finished run cannot be resumed or abandoned',
    'Run of TC-071 stopped', '1. POST /runs/{id}/resume\n2. POST /runs/{id}/abandon\n3. GET the run', 'None',
    'Both refused (409 RUN_FINISHED); status stays Stopped', DAT)
def _():
    a, b = run_call(pm, ctx['run_a'], 'resume'), run_call(pm, ctx['run_a'], 'abandon')
    st = run_status(pm, ctx['run_a'])
    return a.status_code == 409 and b.status_code == 409 and st == 'stopped', f'resume {a.status_code}, abandon {b.status_code}, status {st}'


@tc('TC-073', 'TR-07', 'State transition', 'WF-01', I_, ST, 'BR-55', 'The token budget is used up: Running to Budget exceeded',
    'No active run in the project', '1. POST /runs with token_budget 5000\n2. Poll until the status changes (15 min)', 'token_budget = 5000',
    'Status Budget exceeded', DAT)
def _():
    r = pm.call('POST', P('/runs'), json=run_body(ctx['vid'], token_budget=5000))
    ctx['run_b'] = (data(r) or {}).get('id')
    if ARGS.no_llm:
        return None, f'run {r.status_code}; needs the model to spend tokens'
    ok = wait_for(lambda: run_status(pm, ctx['run_b']) == 'budget_exceeded', 900, 10)
    return r.status_code == 201 and bool(ok), f'run {r.status_code}, status {run_status(pm, ctx["run_b"])}'


@tc('TC-074', 'TR-08', 'State transition', 'WF-01', I_, ST, 'BR-56', 'Raise the budget: Budget exceeded to Running',
    'Run of TC-073 in Budget exceeded', '1. POST /runs/{id}/budget with token_budget 2000000\n2. GET the run', 'token_budget = 2,000,000',
    'Budget raised (200); status Running', DAT)
def _():
    if ARGS.no_llm:
        return None, 'Needs the run of TC-073 to reach Budget exceeded'
    r = run_call(pm, ctx['run_b'], 'budget', {'token_budget': 2000000})
    st = run_status(pm, ctx['run_b'])
    return r.ok and st in ('running', 'awaiting_review'), f'HTTP {r.status_code}, status {st}'


@tc('TC-075', 'TR-11', 'State transition', 'WF-01', I_, ST, '–', 'Abandon a run: active to Failed (Project Manager)',
    'Run of TC-073 active', '1. As Project Manager POST /runs/{id}/abandon\n2. GET the run', 'None', 'Status Failed; a new run can start', DAT)
def _():
    r = run_call(pm, ctx['run_b'], 'abandon')
    st = run_status(pm, ctx['run_b'])
    return r.ok and st == 'failed', f'HTTP {r.status_code}, status {st}'


@tc('TC-076', 'TR-10', 'State transition', 'WF-01', I_, ST, 'BR-14', 'A stage fails: Running to Failed',
    'Stage model of the platform points to an unreachable provider', '1. Set the stage model to a wrong base URL\n2. Start a run\n3. Wait for the end\n4. Restore the model',
    'base_url http://127.0.0.1:9', 'Status Failed with a failure message', DAT, auto='Manual')
def _():
    return None, 'Changes the platform model; run by hand on a test stack'


# ================================================================== Non-functional requirements (Report 3 section 5)
def pctl(xs, p):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(round(p / 100 * (len(xs) - 1))))]


def timed(user, method, path, **kw):
    t = time.perf_counter()
    r = user.call(method, path, **kw)
    return r, time.perf_counter() - t


@tc('TC-050', 'NFR-01', 'NFR', '–', S, 'Performance test', 'NFR-01', 'Authentication response under 100 concurrent requests',
    'Signed in; local Docker stack', '1. Send 100 concurrent GET /auth/me (20 workers)\n2. Compute p95 and p99',
    '100 requests', 'p95 <= 2 s and p99 <= 5 s; no error', DAT)
def _():
    with ThreadPoolExecutor(20) as ex:
        res = list(ex.map(lambda _: timed(pm, 'GET', '/auth/me'), range(100)))
    t = [s for _, s in res]
    bad = sum(1 for r, _ in res if not r.ok)
    p95, p99 = pctl(t, 95), pctl(t, 99)
    return bad == 0 and p95 <= 2 and p99 <= 5, f'p95 {p95:.3f}s, p99 {p99:.3f}s, errors {bad}'


@tc('TC-051', 'NFR-22', 'NFR', '–', S, 'Security test', 'NFR-22', 'Replayed code is refused and sign-out revokes the session at once',
    'Code of TC-003 already used', '1. Verify the used code again\n2. Sign in, POST /auth/logout\n3. Time the next GET /auth/me',
    'once.<tag>, revoke.<tag>', 'Replay refused; next request 401 within 1 s', DAT)
def _():
    replay = User(f'once.{TAG}@example.com').verify(ctx['once_code'])
    u = User(f'revoke.{TAG}@example.com')
    u.sign_in()
    u.call('POST', '/auth/logout')
    me, secs = timed(u, 'GET', '/auth/me')
    return replay.status_code in (400, 401, 422) and me.status_code == 401 and secs <= 1, \
        f'replay {replay.status_code}, me {me.status_code} in {secs:.3f}s'


@tc('TC-052', 'NFR-27', 'NFR', '–', S, 'Security test', 'NFR-27, BR-02', 'Outsider gets no read or write on 12 project endpoints',
    'Outsider is signed in and not a member', '1. Call 12 project endpoints as outsider, 10 times each\n2. Check status and time',
    'Project of TC-008', 'Every call 403/404 with no project data; p95 <= 300 ms', DAT)
def _():
    paths = [('GET', ''), ('GET', '/members'), ('GET', '/settings'), ('GET', '/datasets'), ('GET', f"/datasets/{ctx['did']}"),
             ('GET', f"/datasets/{ctx['did']}/versions/{ctx['vid']}/download"), ('GET', '/runs'), ('GET', '/activity'),
             ('GET', '/files'), ('PATCH', ''), ('POST', '/members'), ('POST', '/runs')]
    res = []
    for _ in range(10):
        for m, p in paths:
            body = {'PATCH': {'description': 'x'}, 'POST': {'email': f'x.{TAG}@example.com', 'role': 'researcher'} if p == '/members' else run_body(ctx['vid'])}.get(m)
            res.append(timed(out, m, P(p), json=body))
    leaks = [r for r, _ in res if r.status_code not in (403, 404) or ctx['pid'] in r.text]
    p95 = pctl([s for _, s in res], 95)
    where = sorted({f'{r.request.method} {r.request.path_url.split(ctx["pid"])[-1] or "/"} {r.status_code}' for r in leaks})
    return not leaks and p95 <= 0.3, f'{len(res)} calls, {len(leaks)} leaks {where}, p95 {p95 * 1000:.0f} ms'


@tc('TC-053', 'NFR-35', 'NFR', '–', S, 'Security test', 'NFR-35, BR-05', 'Audit entry has the real actor, appears fast and cannot be changed',
    'Admin signed in', '1. Rename a project as PM\n2. Poll GET /audit until the entry shows\n3. Try PUT, PATCH, DELETE on /audit\n4. GET /audit/integrity',
    'Project of TC-008', 'Entry with the PM as actor within 2 s; changes refused; chain valid', DAT)
def _():
    w = pm.call('PATCH', P(''), json={'description': f'audit probe {TAG}'})
    t0, hit = time.time(), None
    while time.time() - t0 < 10 and not hit:
        rows = data(pm.call('GET', '/audit', params={'limit': 20, 'project_id': ctx['pid'], 'action': 'project.updated'})) or []
        hit = [e for e in rows if e.get('request_id') == w.headers.get('X-Request-ID') or w.json()['meta']['request_id'] in json.dumps(e)]
        if not hit:
            time.sleep(0.2)
    secs = time.time() - t0
    edits = [admin.call(m, '/audit').status_code for m in ('PUT', 'PATCH', 'DELETE')]
    integ = admin.call('GET', '/audit/integrity')
    return bool(hit) and secs <= 2 and all(c in (403, 404, 405) for c in edits) and integ.ok, \
        f'write {w.status_code}, entry in {secs:.2f}s, edits {edits}, integrity {integ.status_code}'


@tc('TC-144', 'NFR-04', 'NFR', '–', S, 'Performance test', 'NFR-04', 'Active time of each stage of a real run',
    'Run of TC-077 driven with the recommended answers', '1. GET /runs/{id}/stages and /events\n2. Active time = stage end - stage start - time gates stayed open',
    'Run of TC-077', 'Dataset <= 10 min, Hypothesis <= 8, Design <= 10, Execution <= 20, Paper <= 10, total <= 60', DAT)
def _():
    if ARGS.no_llm or not ctx.get('run_f'):
        return None, 'Needs a real run'
    limit = {'dataset': 10, 'hypothesis': 8, 'experiment_design': 10, 'execution': 20, 'writing': 10}
    ev = data(pm.call('GET', R('/events'), params={'limit': 5000})) or []
    ts = lambda x: datetime.fromisoformat(x.replace('Z', '+00:00')).timestamp()
    opened, wait = {}, {}
    for e in ev:
        k = e.get('stage_key')
        if e['type'] == 'run.gate_opened':
            opened[k] = ts(e['ts'])
        elif e['type'] == 'run.gate_closed' and k in opened:
            wait[k] = wait.get(k, 0) + ts(e['ts']) - opened.pop(k)
    out_, ok, total = [], True, 0
    for sg in data(pm.call('GET', R('/stages'))) or []:
        if not sg.get('finished_at'):
            continue
        k = sg['stage_key']
        mins = (ts(sg['finished_at']) - ts(sg['created_at']) - wait.get(k, 0)) / 60
        total += mins
        done = sg['status'] in DONE
        ok &= done and mins <= limit.get(k, 60)
        out_.append(f"{k} {mins:.1f} min {sg['status']}")
    return (ok and total <= 60 and bool(out_)), '; '.join(out_) + f'; total {total:.1f} min'


@tc('TC-145', 'NFR-39', 'NFR', '–', S, 'Decision table', 'NFR-39, BR-23, BR-29', 'Same action rules for user and AI PI actions on 500 paired cases',
    'Paired policy test set of 500 cases over 3 presets and 8 action groups', '1. Run each case as a user action and as an AI PI action\n2. Compare validation result and level\n3. Time the policy check',
    '500 paired cases', '100% same result and level; pinned actions stay Must Ask; p95 <= 500 ms', DAT, auto='Manual')
def _():
    return None, 'The code has no paired policy test set yet'


@tc('TC-054', 'NFR-18', 'NFR', '–', S, 'Reliability test', 'NFR-18', 'Monthly availability and recovery drill',
    'Production monitoring for one month', '1. Read the monthly uptime report\n2. Run a restore drill from backup',
    'None', 'Availability >= 99.5%; RPO <= 15 min; RTO <= 4 h', DAT, auto='Manual')
def _():
    return None, 'Needs a month of production monitoring and a restore drill; not measurable on the local stack'


@tc('TC-055', 'NFR-31', 'NFR', '–', S, 'Accessibility test', 'NFR-31', 'WCAG 2.2 AA on the Decision Inbox and result tables',
    'Frontend running', '1. Run an automated accessibility scan\n2. Check keyboard use and focus by hand', 'None',
    'No AA violation; every action works by keyboard with visible focus', DAT, auto='Manual')
def _():
    return None, 'Manual evaluation on the web application'


# ------------------------------------------------------------------ runner
def main():
    only = {x.strip() for x in ARGS.only.split(',') if x.strip()}
    results = []
    started = time.time()
    for c in CASES:
        if only and c['covers'] not in only and c['id'] not in only:
            continue
        t0 = time.time()
        try:
            ok, note = c['fn']()
        except Exception as exc:  # a broken step is a failed case, with the reason kept
            ok, note = False, f'{type(exc).__name__}: {exc}'[:200]
        res = 'Pending' if ok is None else 'Passed' if ok else 'Failed'
        results.append({k: v for k, v in c.items() if k != 'fn'} | {
            'result': res, 'note': note, 'seconds': round(time.time() - t0, 2),
            'date': datetime.now().strftime('%Y-%m-%d'), 'tag': TAG})
        print(f"{c['id']:8} {c['covers']:7} {res:8} {note}", flush=True)
    json.dump({'api': API, 'tag': TAG, 'started': datetime.fromtimestamp(started).isoformat(timespec='seconds'),
               'seconds': round(time.time() - started), 'results': results}, open(ARGS.out, 'w'), indent=1, ensure_ascii=False)


if __name__ == '__main__':
    main()
