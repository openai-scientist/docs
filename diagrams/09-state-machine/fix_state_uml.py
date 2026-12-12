"""Apply the UML 2 rules to a State Machine drawio file in place.

usage: python3 fix_state_uml.py FILE.drawio [...]

- Choice branches get real guards instead of [Yes]/[No]; the other branch is [else].
- Guard labels sit above the outgoing segment, clear of the diamond.
- Trigger labels start lower case (acronyms such as PI stay).
- Data Management: the dataset approval lifecycle (datasets/approval_state.py, approval.py)
  replaces the Local Node pairing lifecycle, which the platform no longer has.
- Research Engines: the seven "new upstream version" transitions become one transition from the
  composite state "Current version (not stale)" to Stale.
"""
import re
import sys
import xml.etree.ElementTree as E

BASE = 'html=1;fontFamily=Arial;fontColor=#000000;strokeColor=#000000;fillColor=#ffffff;strokeWidth=1;'
STATE = BASE + 'rounded=1;absoluteArcSize=1;arcSize=10;whiteSpace=wrap;fontSize=12;'
CHOICE = BASE + 'rhombus;whiteSpace=wrap;fontSize=12;'
START = BASE + 'ellipse;fillColor=#000000;fontSize=12;'
COMPOSITE = (BASE + 'rounded=1;absoluteArcSize=1;arcSize=16;whiteSpace=wrap;fillColor=none;'
             'verticalAlign=top;align=left;spacingLeft=12;spacingTop=6;fontSize=12;fontStyle=1;')
EDGE = (BASE + 'edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;endArrow=classic;'
        'endSize=7;endFill=1;dashed=0;labelBackgroundColor=#ffffff;fontSize=12;')

GUARDS = {
    'Is code correct and unexpired?': ('code correct and unexpired', 'else'),
    'Are all contract items green?': ('all items green', 'else'),
    'Should the email be sent?': ('email enabled', 'else'),
    'Was delivery successful?': ('delivered', 'else'),
    'Does the user confirm?': ('confirmed', 'else'),
    'Needs manager approval?': ('approval on, uploader not manager', 'else'),
}


def flat(v):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', v or '')).strip()


def place_above(cell, label):
    """Put a guard label above the first horizontal segment, on the side the edge leaves."""
    left = 'exitX=0;' in (cell.get('style') or '')
    w = len(label) * 6.6
    dx = -(w / 2 + 8) if left else (w / 2 + 8)
    old = cell.find('mxGeometry')
    pts = old.find('Array') if old is not None else None
    if old is not None:
        cell.remove(old)
    g = E.SubElement(cell, 'mxGeometry', x='-1', relative='1', **{'as': 'geometry'})
    if pts is not None:
        g.append(pts)
    E.SubElement(g, 'mxPoint', x=f'{dx:.0f}', y='-12', **{'as': 'offset'})


class Page:
    def __init__(self, root):
        self.root, self.n = root, 0

    def node(self, id_, text, x, y, style=STATE, w=170, h=50):
        c = E.SubElement(self.root, 'mxCell', id=id_, value=text, style=style, vertex='1', parent='1')
        E.SubElement(c, 'mxGeometry', x=str(x), y=str(y), width=str(w), height=str(h), **{'as': 'geometry'})
        return c

    def edge(self, a, b, text='', exit_=None, entry=None, pts=(), lab=None):
        st = EDGE
        if exit_:
            st += f'exitX={exit_[0]};exitY={exit_[1]};exitDx=0;exitDy=0;'
        if entry:
            st += f'entryX={entry[0]};entryY={entry[1]};entryDx=0;entryDy=0;'
        self.n += 1
        c = E.SubElement(self.root, 'mxCell', id=f'f{self.n}', value=text, style=st, edge='1', parent='1',
                         source=a, target=b)
        g = E.SubElement(c, 'mxGeometry', relative='1', **{'as': 'geometry'})
        if pts:
            arr = E.SubElement(g, 'Array', **{'as': 'points'})
            for px, py in pts:
                E.SubElement(arr, 'mxPoint', x=str(px), y=str(py))
        if lab:
            g.set('x', str(lab[0]))
            E.SubElement(g, 'mxPoint', x=str(lab[1]), y=str(lab[2]), **{'as': 'offset'})
        return c


def dataset_page():
    root = E.Element('root')
    E.SubElement(root, 'mxCell', id='0')
    E.SubElement(root, 'mxCell', id='1', parent='0')
    p = Page(root)
    p.node('start', '', 406, 40, START, 18, 18)
    p.node('choice', 'Needs manager\napproval?', 325, 100, CHOICE, 180, 80)
    p.node('pending', 'Pending', 40, 260)
    p.node('approved', 'Approved', 620, 260)
    p.node('rejected', 'Rejected', 330, 480)
    p.edge('start', 'choice', 'dataset added', lab=(0, 50, 0))
    p.edge('choice', 'pending', '[yes]', (0, 0.5), (0.5, 0), [(125, 140)])
    p.edge('choice', 'approved', '[else]', (1, 0.5), (0.5, 0), [(705, 140)])
    p.edge('pending', 'approved', 'manager approves', (1, 0.3), (0, 0.3), lab=(0, 0, -12))
    p.edge('approved', 'pending', 'researcher adds version [approval on]', (0, 0.7), (1, 0.7), lab=(0, 0, 14))
    p.edge('pending', 'rejected', 'manager rejects', (0.7, 1), (0, 0.3), [(159, 495)], lab=(0, 50, -12))
    p.edge('rejected', 'pending', 'researcher adds version\n[approval on]', (0, 0.7), (0.3, 1),
           [(91, 515)], lab=(0, -40, -24))
    p.edge('approved', 'rejected', 'manager rejects', (0.3, 1), (1, 0.3), [(671, 495)], lab=(0, -50, -12))
    p.edge('rejected', 'approved', 'manager approves', (1, 0.7), (0.7, 1), [(739, 515)], lab=(0, 40, 14))
    return root


def engines_composite(root):
    cells = {c.get('id'): c for c in root.iter('mxCell')}
    for c in list(root):
        if c.get('edge') == '1' and 'upstream' in (c.get('value') or ''):
            root.remove(c)
    comp = E.Element('mxCell', id='current', value='Current version (not stale)', style=COMPOSITE,
                     vertex='1', parent='1')
    E.SubElement(comp, 'mxGeometry', x='150', y='86', width='860', height='970', **{'as': 'geometry'})
    root.insert(2, comp)  # behind every state
    g = cells['stale'].find('mxGeometry')
    g.set('x', '1100'), g.set('y', '542.2'), g.set('height', '57.6')
    p = Page(root)
    p.edge('current', 'stale', 'new upstream version', (1, 0.5), (0, 0.5), lab=(0, 0, -20))
    for c in root.iter('mxCell'):  # initial transition label clear of the composite border
        if c.get('source') == 'start':
            g = c.find('mxGeometry')
            for o in g.findall('mxPoint'):
                g.remove(o)
            E.SubElement(g, 'mxPoint', x='45', y='-18', **{'as': 'offset'})


def fix(path):
    tree = E.parse(path)
    pages = tree.getroot().findall('diagram')
    for d in pages:
        # Current pages already encode code-backed lifecycle guards and geometry.
        if d.get('scope-status') == 'current-state':
            continue
        model = d.find('mxGraphModel')
        if d.get('name') == 'Data Management':
            model.remove(model.find('root'))
            model.append(dataset_page())
        root = model.find('root')
        if d.get('name') == 'Research Engines' and root.find(".//mxCell[@id='current']") is None:
            engines_composite(root)
        cells = {c.get('id'): c for c in root.iter('mxCell')}
        for c in cells.values():
            if c.get('edge') != '1':
                continue
            v = c.get('value') or ''
            src = cells.get(c.get('source'))
            q = flat(src.get('value')) if src is not None and 'rhombus' in (src.get('style') or '') else None
            if q in GUARDS and v in ('[Yes]', '[No]', '[yes]'):
                v = f'[{GUARDS[q][0 if v.lower() == "[yes]" else 1]}]'
                c.set('value', v)
                for a in ('branch-answer', 'transition-spec'):
                    c.attrib.pop(a, None)
            if q in GUARDS and v.startswith('['):
                place_above(c, v)
            elif re.match(r'[A-Z][a-z]', v):
                c.set('value', v[0].lower() + v[1:])
    tree.write(path, encoding='utf-8', xml_declaration=True)
    print('fixed', path)


if __name__ == '__main__':
    for f in sys.argv[1:]:
        fix(f)
