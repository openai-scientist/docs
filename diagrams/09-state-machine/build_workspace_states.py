"""Build the three existing Workspace tabs, preserving their black/white style.

Sources: workspace/objects.py (ALLOWED); links.py; router.py and turns.py.
The Link page shares code-backed content with the main Report 7 file.

Usage: python3 build_workspace_states.py [out.drawio]
"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

BASE = "html=1;fontFamily=Arial;fontColor=#000000;strokeColor=#000000;fillColor=#ffffff;strokeWidth=1;"
STATE = BASE + "rounded=1;absoluteArcSize=1;arcSize=10;whiteSpace=wrap;fontSize=12;"
COMPOSITE = BASE + "rounded=1;absoluteArcSize=1;arcSize=10;whiteSpace=wrap;fontSize=12;verticalAlign=top;fontStyle=1;"
START = BASE + "ellipse;fillColor=#000000;fontSize=12;"
END = BASE + "ellipse;shape=endState;fillColor=#000000;fontSize=12;"
CHOICE = BASE + "rhombus;whiteSpace=wrap;fontSize=12;"
EDGE = (BASE + "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;"
        "endArrow=classic;endSize=7;endFill=1;labelBackgroundColor=#ffffff;fontSize=11;")
KIND = {"state": STATE, "comp": COMPOSITE, "start": START, "end": END, "choice": CHOICE}
SIZE = {"start": (28, 28), "end": (28, 28), "choice": (36, 36)}

# node: (id, kind, label, x, y[, w, h]); edge: (src, dst, label, ports, (dx, dy) label offset)
PAGES = [
    ("Workspace Object", [
        ("s", "start", "", 66, 40),
        ("c", "choice", "Initial status?", 20, 120, 120, 60),
        ("draft", "state", "draft", 30, 240, 100, 40),
        ("proposed", "state", "proposed", 260, 240, 100, 40),
        ("rejected", "state", "rejected", 260, 380, 100, 40),
        ("off", "comp", "Official", 470, 200, 260, 240),
        ("approved", "state", "approved", 500, 360, 100, 40),
        ("committed", "state", "committed", 500, 240, 100, 40),
        ("superseded", "state", "superseded", 900, 300, 110, 40),
        ("z1", "end", "", 296, 500),
        ("z2", "end", "", 941, 420),
    ], [
        ("s", "c", "/ create_object", "", (0, 0)),
        ("c", "draft", "[status = draft]", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;", (0, 0)),
        ("c", "proposed", "[status = proposed]", "exitX=1;exitY=0.5;entryX=0.5;entryY=0;", (0, -10)),
        ("c", "committed", "[else]", "exitX=0.8;exitY=0;entryX=0.5;entryY=0;", (0, -10)),
        ("draft", "proposed", "transition [to = proposed]", "exitX=1;exitY=0.5;entryX=0;entryY=0.5;", (0, -12)),
        ("proposed", "approved", "transition [to = approved]", "exitX=1;exitY=0.5;entryX=0;entryY=0.5;", (0, 0)),
        ("proposed", "rejected", "transition [to = rejected]", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;", (0, 0)),
        ("off", "superseded", "_became_official [newer version]", "exitX=1;exitY=0.5;entryX=0;entryY=0.5;", (0, -12)),
        ("rejected", "z1", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;", (0, 0)),
        ("superseded", "z2", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;", (0, 0)),
    ]),
    ("Agent Session", [
        ("s", "start", "", 106, 40),
        ("idle", "state", "idle", 40, 130, 160, 40),
        ("running", "state", "running", 40, 290, 160, 40),
        ("c", "choice", "Saved state?", 60, 410, 120, 60),
        ("waiting", "state", "waiting_approval", 320, 418, 140, 40),
    ], [
        ("s", "idle", "/ open_session", "", (0, 0)),
        ("idle", "running", "send_turn", "exitX=0.25;exitY=1;entryX=0.25;entryY=0;", (-40, 0)),
        ("running", "c", "turn_finished / settle session", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;", (0, 0)),
        ("c", "waiting", "[run_state != None]", "exitX=1;exitY=0.5;entryX=0;entryY=0.5;", (0, -12)),
        ("c", "idle", "[else]", "exitX=0;exitY=0.5;entryX=0;entryY=0.5;", (0, 0)),
        ("waiting", "running", "decide_approvals", "exitX=0.5;exitY=0;entryX=1;entryY=0.5;", (0, 0)),
    ]),
]


def cell(i, value, style, x, y, w, h, parent="1"):
    return (f'<mxCell id="{i}" value="{escape(value, {chr(34): "&quot;"})}" style="{style}" vertex="1" '
            f'parent="{parent}"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')


def page(name, nodes, edges):
    out = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
    for n in nodes:
        nid, kind, label, x, y = n[:5]
        w, h = n[5:7] if len(n) > 5 else SIZE[kind]
        out.append(cell(nid, label, KIND[kind], x, y, w, h))
    for k, (a, b, label, ports, (dx, dy)) in enumerate(edges):
        geo = '<mxGeometry relative="1" as="geometry">'
        if dx or dy:
            geo += f'<mxPoint x="{dx}" y="{dy}" as="offset"/>'
        if name == "Workspace Object" and a == "c" and b == "committed":
            geo += '<Array as="points"><mxPoint x="116" y="90"/><mxPoint x="550" y="90"/></Array>'
        geo += "</mxGeometry>"
        out.append(f'<mxCell id="e{k}" value="{escape(label)}" style="{EDGE}{ports}" edge="1" parent="1" '
                   f'source="{a}" target="{b}">{geo}</mxCell>')
    body = "".join(out)
    return (f'<diagram id="{name.replace(" ", "-").lower()}" name="{name}"><mxGraphModel grid="1" gridSize="10" '
            f'page="1" pageWidth="1000" pageHeight="700" background="#ffffff"><root>{body}</root></mxGraphModel></diagram>')


def main():
    from build_state_v2 import link, write_mermaid
    import xml.etree.ElementTree as E
    out = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "State-Machine-Workspace.drawio")
    mx = E.fromstring('<mxfile host="drawio">' + "".join(page(*p) for p in PAGES) + "</mxfile>")
    d = E.Element('diagram', id='link', name='Link', **{'scope-status': 'current-state', 'source-ref': 'workspace/links.py'})
    model = E.SubElement(d, 'mxGraphModel', grid='1', gridSize='10', page='1', pageWidth='1000', pageHeight='1000', background='#ffffff')
    root = link().root
    # Match this file's existing 40px states and 11pt edge labels.
    for c in root.findall('mxCell'):
        c.set('style', c.get('style', '').replace('fontSize=12;', 'fontSize=11;') if c.get('edge') else c.get('style', ''))
        g = c.find('mxGeometry')
        if g is not None:
            for attr in ('x', 'y', 'width', 'height'):
                if g.get(attr) and g.get('relative') != '1':
                    g.set(attr, str(round(float(g.get(attr)) * .8 / 10) * 10))
            for point in g.findall('.//mxPoint'):
                for attr in ('x', 'y'):
                    if point.get(attr):
                        point.set(attr, str(round(float(point.get(attr)) * .8 / 10) * 10))
    model.append(root)
    mx.insert(1, d)
    for d in mx.findall('diagram'):
        d.set('scope-status', 'current-state')
        if d.get('name') == 'Workspace Object':
            d.set('source-ref', 'workspace/objects.py: ALLOWED, _became_official')
            r = d.find('.//root')
            for c in r.findall('mxCell'):
                if c.get('id') in ('approved', 'committed'):
                    c.set('parent', 'off')
                    g = c.find('mxGeometry')
                    g.set('x', str(float(g.get('x')) - 470))
                    g.set('y', str(float(g.get('y')) - 200))
        elif d.get('name') == 'Agent Session':
            d.set('source-ref', 'workspace/router.py; workspace/turns.py: set_running, Turns._run')
    from state_labels import relabel
    for d in mx.findall('diagram'):
        relabel(d)
    E.indent(mx, space='  ')
    E.ElementTree(mx).write(out, encoding='utf-8', xml_declaration=True)
    print(out)
    if out.resolve() == (Path(__file__).parent / "State-Machine-Workspace.drawio").resolve():
        write_mermaid()


if __name__ == "__main__":
    main()
