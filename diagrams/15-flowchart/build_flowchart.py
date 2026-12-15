"""Build the Experiment Design submission-check flowchart, retaining the original style."""
import sys
from xml.sax.saxutils import escape

N = []  # (id, label, x, y, w, h, kind)
E = []  # (src, dst, label)
def node(i, label, x, y, kind="step", w=240, h=60):
    N.append((i, label, x, y, w, h, kind))
def edge(a, b, label=""):
    E.append((a, b, label))

X = 300
C = X + 100  # centre column for decision and control nodes
node("s", "", C + 6, 20, "init", 28, 28)
node("w", "Develop the design steps with Methodologist and Skeptic review", X, 90)
node("st", "Validate Protocol decisions and current inputs", X, 200)
node("d1", "", C, 310, "dec", 40, 40)
node("d2", "", C, 410, "dec", 40, 40)
node("rv", "Critic reviews the current Protocol; Researcher responds to findings", X, 610)
node("d3", "", C, 720, "dec", 40, 40)
node("pi", "Submit current Protocol for Project Manager review", X, 830)
node("d4", "", C, 940, "dec", 40, 40)
node("e", "Project Manager locks Protocol version and hash", X, 1030)
node("z", "", C + 6, 1130, "final", 28, 28)
node("rj", "Refuse submission and list blocking findings", 20, 300, "stop", 200, 60)
node("z1", "", 106, 400, "final", 28, 28)
node("sp", "Refuse submission until blocking findings are resolved", 20, 710, "stop", 200, 60)
node("z2", "", 106, 810, "final", 28, 28)
node("rp", "Dry run in the sandbox with the holdout still sealed", 720, 400, "step", 220, 80)
node("d5", "", 810, 530, "dec", 40, 40)
node("gp", "Record dry-run problems; submission remains blocked", 730, 660, "stop", 200, 60)
node("z3", "", 816, 760, "final", 28, 28)
node("ret", "Return design for changes", 730, 930, "stop", 200, 60)
node("z4", "", 816, 1030, "final", 28, 28)

edge("s", "w"); edge("w", "st"); edge("st", "d1")
edge("d1", "rj", "[blocking findings]"); edge("d1", "d2", "[else]")
edge("d2", "rp", "[dry run required]"); edge("d2", "rv", "[else]")
edge("rp", "d5"); edge("d5", "rv", "[passed]"); edge("d5", "gp", "[else]")
edge("rv", "d3"); edge("d3", "sp", "[unresolved blocking findings]"); edge("d3", "pi", "[else]")
edge("pi", "d4"); edge("d4", "e", "[approved]"); edge("d4", "ret", "[else]")
edge("e", "z"); edge("rj", "z1"); edge("sp", "z2"); edge("gp", "z3")
edge("ret", "z4")

STY = {
 "term": "rounded=1;arcSize=50;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#333333;fontSize=13;fontStyle=1;",
 "step": "rounded=1;arcSize=10;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#333333;fontSize=13;",
 "init": "ellipse;fillColor=#000000;strokeColor=#000000;",
 "final": "ellipse;shape=endState;fillColor=#000000;strokeColor=#000000;",
 "dec": "rhombus;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#333333;fontSize=12;",
 "stop": "rounded=1;arcSize=10;whiteSpace=wrap;html=1;fillColor=#f5f5f5;strokeColor=#666666;fontSize=13;",
}
cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
for i, l, x, y, w, h, k in N:
    cells.append(f'<mxCell id="{i}" value="{escape(l)}" style="{STY[k]}" vertex="1" parent="1">'
                 f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
loop = {("d5", "rv"): "exitX=0;exitY=0.5;entryX=1;entryY=0.5;",
        ("d2", "rp"): "exitX=1;exitY=0.5;entryX=0;entryY=0.375;"}
for n, (a, b, l) in enumerate(E):
    st = "edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=block;endFill=1;strokeColor=#333333;fontSize=12;labelBackgroundColor=#FFFFFF;" + loop.get((a, b), "")
    pts = {("d5", "rv"): [(660, 550), (660, 640)]}.get((a, b))
    gx = ' x="-0.7"' if (a, b) == ("d5", "rv") else ''
    geo = (f'<mxGeometry{gx} relative="1" as="geometry"><Array as="points">'
           + "".join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in pts) + '</Array></mxGeometry>') if pts else '<mxGeometry relative="1" as="geometry"/>'
    cells.append(f'<mxCell id="e{n}" value="{escape(l)}" style="{st}" edge="1" parent="1" source="{a}" target="{b}">{geo}</mxCell>')
xml = ('<mxfile><diagram id="flow" name="Flowchart"><mxGraphModel grid="0" page="0"><root>'
       + "".join(cells) + "</root></mxGraphModel></diagram></mxfile>")
open(sys.argv[1] if len(sys.argv) > 1 else "Flowchart-Research-Pipeline.drawio", "w").write(xml)
