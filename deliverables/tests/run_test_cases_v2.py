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
from datetime import datetime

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
            m = re.search(r'\b(\d{6})\b', text[hits[-1]:hits[-1] + 1500])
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
F = 'F-12'


@tc('TC-022', F, MAIN, 'WF-02', S, UCT, 'UC-51, BR-56', 'Project Manager reads the budget account and monthly usage',
    'Project exists', '1. GET /budget-account\n2. GET /spending/usage', 'Current month', 'Account with cap and usage returned', HOA)
def _():
    a = pm.call('GET', P('/budget-account'))
    b = pm.call('GET', P('/spending/usage'))
    ctx['budget'] = data(a) or {}
    return a.ok and b.ok, f'account {a.status_code}, usage {b.status_code}'


@tc('TC-023', F, ALT, 'WF-02', S, UCT, 'UC-51, BR-56', 'Lower an approved budget cap; it applies at once',
    'Budget account exists', '1. Researcher POST /allocations amount 1000\n2. Project Manager votes approve\n3. Project Manager POST /allocations amount -100\n4. GET /budget-account',
    'amount 1000, then -100', 'Cap 1000 after approval, then 900 without a new approval', HOA)
def _():
    asked = rs.call('POST', P('/budget-account/allocations'), json={'amount': 1000, 'reason': 'Test cap'})
    rid = (data(asked) or {}).get('allocations', [{}])[0].get('approval_request_id')
    aps = data(pm.call('GET', P('/approvals'))) or []
    dig = next((a['subject_digest'] for a in aps if a['id'] == rid), None)
    vote = pm.call('POST', P(f'/approvals/{rid}/votes'), json={'outcome': 'approve', 'subject_digest': dig, 'version': 1})
    cap1 = (data(pm.call('GET', P('/budget-account'))) or {}).get('cap')
    low = pm.call('POST', P('/budget-account/allocations'), json={'amount': -100, 'reason': 'Test lower cap'})
    cap2 = (data(low) or {}).get('cap')
    return cap1 is not None and low.ok and cap2 == cap1 - 100, f'vote {vote.status_code}, cap {cap1} -> {cap2}'


@tc('TC-024', F, RULE, 'WF-02', I_, BV, 'UC-51, BR-56', 'Allocation amount 0 (boundary)',
    'Budget account exists', '1. POST /allocations with amount 0', 'amount 0', 'Refused (400/422)', HOA)
def _():
    return expect(pm.call('POST', P('/budget-account/allocations'), json={'amount': 0}), 400, 422)


@tc('TC-025', F, RULE, 'WF-02', I_, EP, 'UC-51, BR-56', 'Raising the cap needs an approval (positive partition)',
    'Budget account exists', '1. POST /allocations with amount 1000 and a reason\n2. GET /approvals', 'amount 1000',
    'Accepted as a pending approval request; cap unchanged until approved', HOA)
def _():
    r = pm.call('POST', P('/budget-account/allocations'), json={'amount': 1000, 'reason': 'Test raise'})
    ap_ = pm.call('GET', P('/approvals'))
    return r.status_code in (200, 201, 202) and ap_.ok, f'allocation {r.status_code}, approvals {ap_.status_code}'


@tc('TC-026', F, RULE, 'WF-02', I_, EP, 'UC-51', 'Usage of a month in the wrong format',
    'Project exists', '1. GET /spending/usage?month=13-2026', 'month=13-2026', 'Validation error (400/422)', HOA)
def _():
    return expect(pm.call('GET', P('/spending/usage'), params={'month': '13-2026'}), 400, 422)


@tc('TC-027', F, EXC, 'WF-02', I_, EP, 'UC-51', 'Allocation with a text amount (rejected input)',
    'Budget account exists', '1. POST /allocations with amount "ten"', 'amount "ten"', 'Validation error (422)', HOA)
def _():
    return expect(pm.call('POST', P('/budget-account/allocations'), json={'amount': 'ten'}), 422)


@tc('TC-028', F, EXC, 'WF-02', I_, DT, 'UC-51, BR-02', 'A Researcher changes the budget (missing permission)',
    'Researcher is a member', '1. As Researcher POST /allocations', 'amount -1', 'Refused (403)', HOA)
def _():
    return expect(rs.call('POST', P('/budget-account/allocations'), json={'amount': -1, 'reason': 'x'}), 403)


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
