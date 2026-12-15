"""Check editable lifecycle graphs against literal statuses in the product source.

No backend imports, services or credentials are needed. Source code is read-only.
"""
import ast
import re
from pathlib import Path
import xml.etree.ElementTree as E

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[2] / 'capstone-projects/projects/logos/services/management/src/management'


def assigned(path, name):
    names = {}

    class Resolve(ast.NodeTransformer):
        def visit_Name(self, node):
            if node.id in names:
                return ast.parse(repr(names[node.id]), mode='eval').body
            return node

    for n in ast.parse((SOURCE / path).read_text()).body:
        if not isinstance(n, ast.Assign):
            continue
        try:
            value = ast.literal_eval(Resolve().visit(n.value))
        except (ValueError, TypeError):
            continue
        for target in n.targets:
            if isinstance(target, ast.Name):
                names[target.id] = value
            elif isinstance(target, ast.Tuple):
                names.update((t.id, v) for t, v in zip(target.elts, value) if isinstance(t, ast.Name))
        if name in names:
            return names[name]
    raise AssertionError(f'{path}: missing {name}')


def sql_statuses(path, prefix='status'):
    text = (SOURCE / path).read_text()
    match = re.search(rf'{prefix} IN \(([^)]+)\)', text)
    assert match, path
    return set(re.findall(r"'([^']+)'", match[1]))


def states(d):
    return {c.get('value') for c in d.findall('.//mxCell')
            if c.get('vertex') == '1' and 'rounded=1;' in c.get('style', '')
            and c.get('id') != 'off'}


def validate():
    main = E.parse(HERE / 'State-Machine-Diagrams.drawio').getroot().findall('diagram')
    extra = E.parse(HERE / 'State-Machine-Workspace.drawio').getroot().findall('diagram')
    assert len(main) == 8 and len(extra) == 4, 'Existing page counts must be preserved'
    objects = assigned('workspace/objects.py', 'ALLOWED')
    object_states = set().union(*objects.values())
    checks = {
        'Project Workspace': sql_statuses('projects/models.py'),
        'Data Management': set(assigned('datasets/approval_state.py', 'DECISION_STATUS').values()) | {'pending'},
        'Workspace Run': set(assigned('workspace/runs.py', 'ENDS')) | {'running'},
        'Design Protocol': set(assigned('workspace/design/service.py', 'EDITABLE')) | {'proposed'},
        'Link': set(assigned('workspace/links.py', 'STATUS_TEXT')),
        'Notifications & Integrations': set(),
        'Administration & Monitoring': sql_statuses('monitoring/models.py'),
        'Workspace Object': object_states,
        'Agent Session': {'idle'} | set(assigned('workspace/runs.py', 'BUSY')),
    }
    # Check the email states from the NotificationEmail class's actual SQL constraint.
    project_models = (SOURCE / 'projects/models.py').read_text()
    email = project_models[project_models.index('class NotificationEmail'):]
    checks['Notifications & Integrations'] = set(re.findall(r"'([^']+)'", re.search(r'status IN \(([^)]+)\)', email)[1]))
    for d in main + extra:
        name = d.get('name')
        if name in checks:
            # Diagrams show readable state names ("Changes requested") for code values ("changes_requested").
            norm = lambda xs: {x.lower().replace('_', ' ') for x in xs}
            assert norm(states(d)) == norm(checks[name]), (name, states(d), checks[name])
        cells = {c.get('id'): c for c in d.findall('.//mxCell')}
        edges = [c for c in cells.values() if c.get('edge') == '1']
        assert len(cells) == len(d.findall('.//mxCell')), (name, 'duplicate ids')
        starts = []
        for c in cells.values():
            st = c.get('style', '')
            if c.get('vertex') == '1' and 'ellipse;' in st and 'shape=endState;' not in st:
                starts.append(c.get('id'))
                outgoing = [e for e in edges if e.get('source') == c.get('id')]
                assert len(outgoing) == 1 and not outgoing[0].get('value', '').strip().lstrip().startswith('['), (name, 'initial')
                assert not outgoing[0].get('value') or outgoing[0].get('value').startswith('/'), (name, 'initial trigger')
            if 'shape=endState;' in st:
                assert not any(e.get('source') == c.get('id') for e in edges), (name, 'final exit')
            if 'rhombus;' in st:
                outgoing = [e.get('value', '') for e in edges if e.get('source') == c.get('id')]
                assert c.get('value', '').endswith('?') and any(v.startswith('[else]') for v in outgoing), (name, 'choice')
                assert all(v.startswith('[') for v in outgoing), (name, 'choice guards')
        reached = set(starts)
        while True:
            before = set(reached)
            reached |= {e.get('target') for e in edges if e.get('source') in reached}
            reached |= {cells[i].get('parent') for i in reached if i in cells}
            if reached == before:
                break
        assert all(c.get('id') in reached for c in cells.values() if c.get('vertex') == '1'), (name, 'unreachable state')
        for e in edges:
            assert e.get('source') in cells and e.get('target') in cells, (name, 'dangling edge')
            assert 'orthogonalEdgeStyle' in e.get('style', ''), (name, 'nonorthogonal edge')
            text = e.get('value', '')
            assert not text or not text[0].isupper(), (name, 'uppercase trigger', text)
        print(f'PASS {name}: {len(states(d))} states, {len(edges)} transitions')
    print('PASS 2 editable files / 11 pages; literal source statuses and graph structure')


if __name__ == '__main__':
    validate()
