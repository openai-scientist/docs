"""Build the current Workspace lifecycles in the existing Report 7 drawing style.

Run: python3 diagrams/09-state-machine/build_state_v2.py
The approved email sign-in drawing is retained; seven other pages are code-backed.
See State-Machine-Diagrams-design.md for source paths and implementation gaps.
"""
from pathlib import Path
import xml.etree.ElementTree as E

HERE = Path(__file__).resolve().parent
BASE = 'html=1;fontFamily=Arial;fontColor=#000000;strokeColor=#000000;fillColor=#ffffff;strokeWidth=1;'
STATE = BASE + 'rounded=1;absoluteArcSize=1;arcSize=10;whiteSpace=wrap;fontSize=12;'
START = BASE + 'ellipse;fillColor=#000000;fontSize=12;'
END = BASE + 'ellipse;shape=endState;fillColor=#000000;fontSize=12;'
CHOICE = BASE + 'rhombus;whiteSpace=wrap;fontSize=12;'
EDGE = (BASE + 'edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;'
        'endArrow=classic;endSize=7;endFill=1;dashed=0;labelBackgroundColor=#ffffff;fontSize=12;')
W, H = 170, 50


class Page:
    def __init__(self, source=''):
        self.root = E.Element('root')
        E.SubElement(self.root, 'mxCell', id='0')
        E.SubElement(self.root, 'mxCell', id='1', parent='0')
        self.n, self.source = 0, source

    def node(self, id_, text, x, y, style=STATE, w=W, h=H):
        c = E.SubElement(self.root, 'mxCell', id=id_, value=text, style=style, vertex='1', parent='1')
        E.SubElement(c, 'mxGeometry', x=str(x), y=str(y), width=str(w), height=str(h), **{'as': 'geometry'})
        return c

    def start(self, x, y):
        self.node('start', '', x - 10, y, START, 20, 20)

    def end(self, id_, x, y):
        self.node(id_, '', x - 10, y, END, 20, 20)

    def edge(self, a, b, text='', exit_=(.5, 1), entry=(.5, 0), pts=(), offset=(0, 0), pos=0, ref=''):
        st = EDGE + f'exitX={exit_[0]};exitY={exit_[1]};exitDx=0;exitDy=0;entryX={entry[0]};entryY={entry[1]};entryDx=0;entryDy=0;'
        self.n += 1
        c = E.SubElement(self.root, 'mxCell', id=f'e{self.n}', value=text, style=st, edge='1', parent='1', source=a, target=b)
        c.set('source-ref', ref or self.source)
        c.set('transition-spec', text)
        g = E.SubElement(c, 'mxGeometry', x=str(pos), relative='1', **{'as': 'geometry'})
        if pts:
            arr = E.SubElement(g, 'Array', **{'as': 'points'})
            for px, py in pts:
                E.SubElement(arr, 'mxPoint', x=str(px), y=str(py))
        if offset != (0, 0):
            E.SubElement(g, 'mxPoint', x=str(offset[0]), y=str(offset[1]), **{'as': 'offset'})
        return c


def project():
    p = Page('projects/project_status.py; projects/router/projects.py')
    p.start(300, 40)
    for id_, x, y in [('draft', 215, 100), ('data_ready', 215, 270), ('researching', 215, 450), ('needs_review', 700, 450), ('completed', 700, 270)]:
        p.node(id_, id_, x, y)
    p.edge('start', 'draft')
    p.edge('draft', 'data_ready', 'refresh_project_status\n[has_data; no active run]', (.3, 1), (.3, 0), offset=(-85, 0))
    p.edge('data_ready', 'draft', 'refresh_project_status\n[no data; no active run]', (.7, 0), (.7, 1), offset=(90, 0))
    p.edge('data_ready', 'researching', 'refresh_project_status\n[active run; not awaiting_review]', (.3, 1), (.3, 0), offset=(-110, 0))
    p.edge('researching', 'data_ready', 'refresh_project_status\n[no active run; has_data]', (.7, 0), (.7, 1), offset=(110, 0))
    p.edge('researching', 'needs_review', 'refresh_project_status [awaiting_review]', (1, .3), (0, .3), offset=(0, -15))
    p.edge('needs_review', 'researching', 'refresh_project_status [active; not awaiting_review]', (0, .7), (1, .7), offset=(0, 20))
    p.edge('needs_review', 'data_ready', 'refresh_project_status\n[no active run; has_data]', (.5, 1), (0, .7), [(785, 650), (150, 650), (150, 305)], offset=(0, 15), pos=-.45)
    p.edge('data_ready', 'completed', 'complete_project [no active run]', (1, .3), (0, .3), offset=(0, -15))
    p.edge('completed', 'data_ready', 'reopen_project [has_data; no active run]', (0, .7), (1, .7), offset=(0, 18))
    p.edge('draft', 'completed', 'complete_project [no active run]', (1, .3), (.5, 0), [(785, 115)], offset=(0, -15), pos=-.45)
    p.edge('completed', 'draft', 'reopen_project [no data; no active run]', (.7, 0), (.7, 0), [(819, 60), (334, 60)], offset=(0, -15))
    return p


def run():
    p = Page('workspace/runs.py: Run.status, ENDS, ensure_finishable, finish_run')
    p.start(530, 40)
    p.node('running', 'Running', 445, 120)
    for id_, x in [('abandoned', 40), ('stopped', 310), ('failed', 580), ('completed', 850)]:
        p.node(id_, id_.capitalize(), x, 400)
        p.end(id_ + '-end', x + 85, 520)
        p.edge(id_, id_ + '-end')
    p.edge('start', 'running', '/ start a Run', offset=(65, 0))
    # Each end requires ensure_finishable: no running/waiting_approval session remains.
    for id_, port, x, y in [('abandoned', .1, 125, 230), ('stopped', .35, 395, 300), ('failed', .65, 665, 300), ('completed', .9, 935, 230)]:
        p.edge('running', id_, (f'finish\n[{id_}, with reason]\n/ freeze outputs' if id_ != 'completed' else 'finish [completed]\n/ freeze outputs'), (port, 1), (.5, 0), [(445 + 170 * port, y), (x, y)], offset=(0, -18), pos=0)
    for c in p.root.findall('mxCell'):
        if c.get('source') == 'running':
            c.set('transition-spec', c.get('value') + '; guard: no busy AgentSession; non-completed endings require reason')
    return p


def protocol():
    p = Page('workspace/design/service.py: Design.status, EDITABLE; workspace/design/routes.py: create_design, submit_design, approve_design, return_design')
    p.start(400, 40)
    p.node('draft', 'draft', 315, 120)
    p.node('proposed', 'proposed', 315, 330)
    p.node('rejected', 'rejected', 30, 540)
    p.node('committed', 'committed', 770, 330)
    p.edge('start', 'draft', '/ create_design', offset=(70, 0))
    p.edge('draft', 'proposed', 'submit_design [no blockers]\n/ create proposed version', offset=(110, 0))
    p.edge('proposed', 'rejected', 'return_design / record reason', (.2, 1), (.5, 0), [(349, 470), (115, 470)], offset=(0, -15))
    p.edge('rejected', 'proposed', 'submit_design [no blockers]\n/ create new version', (0, .4), (0, .4), [(0, 560), (0, 350)], offset=(-100, 0))
    p.edge('proposed', 'committed', 'approve_design [lock allowed]\n/ approve; commit locked version', (1, .6), (0, .6), offset=(0, 24))
    p.edge('committed', 'proposed', 'submit_design [deviation; no blockers]\n/ create proposed version', (.5, 0), (.8, 0), [(855, 240), (451, 240)], offset=(0, -20))
    return p


def link():
    p = Page('workspace/links.py: DECISIONS, OPEN, request_link, decide, revise, withdraw, respond')
    p.start(530, 40)
    for id_, x, y in [('submitted', 445, 130), ('changes_requested', 40, 320), ('rejected', 850, 320), ('approved', 445, 500), ('withdrawn', 40, 700), ('accepted', 445, 850), ('declined', 850, 700)]:
        p.node(id_, id_.replace('_', ' ').capitalize(), x, y)
    p.edge('start', 'submitted', '/ request a Link', offset=(70, 0))
    p.edge('submitted', 'changes_requested', 'decide [request changes]\n/ record reason', (.2, 1), (.5, 0), [(479, 250), (125, 250)], offset=(-138, -18))
    p.edge('submitted', 'rejected', 'decide [reject] / record reason', (.8, 1), (.5, 0), [(581, 250), (935, 250)], offset=(0, -18))
    p.edge('submitted', 'approved', 'decide [approve]\n/ record approved version', (.5, 1), (.5, 0), offset=(100, 0))
    p.edge('changes_requested', 'submitted', 'revise / new submission', (0, .5), (0, .5), [(0, 345), (0, 155)], offset=(0, -15), pos=.5)
    p.edge('approved', 'accepted', 'respond [accept]\n/ pin approved inputs', (.5, 1), (.5, 0), offset=(90, 0))
    p.edge('approved', 'declined', 'respond [decline] / start nothing', (1, .5), (.5, 0), [(935, 525)], offset=(0, -18), pos=-.5)
    p.edge('changes_requested', 'withdrawn', 'withdraw [requester or manager]', (.5, 1), (.5, 0), offset=(-105, 0))
    p.edge('submitted', 'withdrawn', 'withdraw [requester or manager]', (0, .8), (1, .2), [(300, 170), (300, 710)], offset=(-15, 0), pos=.25)
    p.edge('approved', 'withdrawn', 'withdraw [requester or manager]', (0, .8), (1, .8), [(350, 540), (350, 740)], offset=(15, 0))
    for id_, x, y in [('withdrawn', 125, 820), ('rejected', 1100, 335), ('accepted', 530, 970), ('declined', 935, 820)]:
        p.end(id_ + '-end', x, y)
        if id_ == 'rejected':
            p.edge(id_, id_ + '-end', exit_=(1, .5), entry=(0, .5))
        else:
            p.edge(id_, id_ + '-end')
    return p


def dataset():
    import fix_state_uml
    p = Page('datasets/approval_state.py; datasets/approval.py')
    p.root = fix_state_uml.dataset_page()
    for c in p.root.findall('mxCell'):
        if c.get('vertex') == '1' and c.get('id') in ('pending', 'approved', 'rejected'):
            c.set('value', c.get('id'))
        if c.get('edge') == '1':
            c.set('source-ref', p.source)
            v = c.get('value') or ''
            v = v.replace('[yes]', '[approval_required and\nnot is_active_manager]')
            v = v.replace('manager approves', 'decide_dataset_approval [decision = approve]')
            v = v.replace('manager rejects', 'decide_dataset_approval [decision = reject]')
            v = v.replace('researcher adds version', 'settle_new_version').replace('[approval on]', '[approval_required; not manager]')
            if c.get('source') == 'start':
                v = '/ settle_new_dataset'
            c.set('value', v)
            c.set('transition-spec', v)
    return p


def email():
    p = Page('notifications/email_dispatch.py: send_pending, _send_one, _message; MAX_ATTEMPTS = 3')
    p.start(400, 40)
    for id_, x, y in [('pending', 315, 120), ('sending', 315, 330), ('sent', 650, 540), ('failed', 315, 720), ('skipped', 20, 330)]:
        p.node(id_, id_, x, y)
    p.node('delivery', 'Delivered?', 310, 500, CHOICE, 180, 80)
    p.edge('start', 'pending')
    p.edge('pending', 'sending', '_send_one [message != None]\n/ attempts += 1', offset=(100, 0))
    p.edge('pending', 'skipped', '_send_one [message = None]', (0, .5), (.5, 0), [(105, 145)], offset=(0, -18), pos=-.35)
    p.edge('sending', 'delivery', 'send / receive result', offset=(95, 0))
    p.edge('delivery', 'sent', '[sent]', (1, .5), (0, .5), [(570, 540), (570, 565)], offset=(0, -18))
    p.edge('delivery', 'failed', '[not sent; attempts >= MAX_ATTEMPTS]', (.5, 1), (.5, 0), offset=(145, 0))
    p.edge('delivery', 'pending', '[else] / retry', (0, .5), (0, .8), [(250, 540), (250, 160)], offset=(-65, 0))
    p.edge('pending', 'skipped', 'send_pending [preparation error]', (0, .8), (0, .5), [(0, 160), (0, 355)], offset=(0, -20), pos=-.4)
    for id_, x, y in [('sent', 735, 670), ('failed', 400, 850), ('skipped', 105, 460)]:
        p.end(id_ + '-end', x, y)
        p.edge(id_, id_ + '-end')
    return p


def alert():
    p = Page('monitoring/alerts.py: MonitoringAlertEvaluator.evaluate; monitoring/models.py: MonitoringAlert')
    p.start(400, 40)
    p.node('active', 'active', 315, 130)
    p.node('resolved', 'resolved', 315, 340)
    p.end('resolved-end', 400, 480)
    p.edge('start', 'active', '/ create alert', offset=(70, 0))
    p.edge('active', 'active', 'acknowledge_monitoring_alert\n/ record acknowledged_at', (1, .7), (1, .3), [(650, 165), (650, 145)], offset=(100, 0), ref='monitoring/router/admin_log_monitoring.py: acknowledge_monitoring_alert')
    p.edge('active', 'resolved', 'evaluate [error_rate <= recovery]\n/ set resolved_at; clear active_key', offset=(130, 0))
    p.edge('resolved', 'resolved-end')
    return p


def write_tree(tree, path):
    E.indent(tree, space='  ')
    tree.write(path, encoding='utf-8', xml_declaration=True)
    print(path)


def write_mermaid():
    """Regenerate the textual companion from the editable graphs; no image export."""
    import re
    lines = ['# State Machine Diagrams - current Workspace lifecycles', '',
             'Generated from both editable files. Draw.io remains the geometry source.', '',
             'Scope and code gaps: [design inventory](State-Machine-Diagrams-design.md).', '']
    for filename in ('State-Machine-Diagrams.drawio', 'State-Machine-Workspace.drawio'):
        path = HERE / filename
        for d in E.parse(path).getroot().findall('diagram'):
            lines += [f'## {filename} / {d.get("name")}', '', '```mermaid', 'stateDiagram-v2']
            vertices = {c.get('id'): c for c in d.findall('.//mxCell') if c.get('vertex') == '1'}
            aliases = {}
            for key, c in vertices.items():
                style = c.get('style', '')
                alias = 's_' + re.sub(r'[^a-zA-Z0-9_]', '_', key)
                if 'ellipse;' in style:
                    alias = '[*]'
                aliases[key] = alias
            def emit(parent, indent):
                for key, c in vertices.items():
                    if c.get('parent') != parent or aliases[key] == '[*]':
                        continue
                    alias = aliases[key]
                    text = c.get('value', '').replace('"', "'").replace('\n', ' ')
                    if 'rhombus;' in c.get('style', ''):
                        lines.append(f'{indent}state {alias} <<choice>>')
                    elif any(v.get('parent') == key for v in vertices.values()):
                        lines.append(f'{indent}state "{text}" as {alias} {{')
                        emit(key, indent + '    ')
                        lines.append(indent + '}')
                    else:
                        lines.append(f'{indent}state "{text}" as {alias}')
            emit('1', '    ')
            for c in d.findall('.//mxCell'):
                if c.get('edge') != '1':
                    continue
                text = c.get('value', '').replace('\n', ' ')
                suffix = ': ' + text if text else ''
                lines.append(f'    {aliases[c.get("source")]} --> {aliases[c.get("target")]}{suffix}')
            lines += ['```', '']
    (HERE / 'State-Machine-Diagrams-Mermaid.md').write_text('\n'.join(lines))


def build():
    path = HERE / 'State-Machine-Diagrams.drawio'
    tree = E.parse(path)
    pages = tree.getroot().findall('diagram')
    if len(pages) != 8:
        raise ValueError('Expected the eight existing Report 7 tabs')
    definitions = [(1, 'Project Workspace', 'project', project), (2, 'Data Management', 'data-management', dataset), (3, 'Workspace Run', 'workspace-run', run), (4, 'Design Protocol', 'design-protocol', protocol), (5, 'Link', 'link', link), (6, 'Notifications & Integrations', 'notifications-integrations', email), (7, 'Administration & Monitoring', 'administration-monitoring', alert)]
    for idx, name, key, factory in definitions:
        d = pages[idx]
        for attr in list(d.attrib):
            if attr not in ('name', 'id', 'reference-style'):
                del d.attrib[attr]
        d.set('name', name)
        d.set('id', key)
        d.set('scope-status', 'current-state')
        p = factory()
        d.set('source-ref', p.source)
        model = d.find('mxGraphModel')
        model.remove(model.find('root'))
        model.append(p.root)
    # This tab models a sign-in attempt, not User.status.
    auth = pages[0]
    auth.set('scope-status', 'current-state')
    auth.set('source-ref', 'identity/router/auth.py: start_email_sign_in, verify_email_code; identity/one_time_codes.py: check_code')
    for c in auth.findall('.//mxCell'):
        if c.get('source') == 'valid-code':
            c.set('value', '[code valid and usable]' if c.get('target') == 'signed-in' else '[else]')
            c.set('transition-spec', c.get('value'))
            for attr in ('branch-answer', 'guard-expression'):
                c.attrib.pop(attr, None)
    from state_labels import relabel
    for d in pages:
        relabel(d)
    write_tree(tree, path)
    write_mermaid()


if __name__ == '__main__':
    build()
