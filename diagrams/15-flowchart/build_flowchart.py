"""Build the Report 4 algorithm flowchart (configured pipeline, recovery, review)."""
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
node("d1", "", C, 90, "dec", 40, 40)
node("d2", "", C, 190, "dec", 40, 40)
node("w", "Create Research Run, record pipeline and start first stage", X, 290)
node("st", "Run stage and check stage contract", X, 400)
node("d3", "", C, 510, "dec", 40, 40)
node("rv", "Independent review of artifact version", X, 610)
node("d4", "", C, 720, "dec", 40, 40)
node("pi", "Consult AI PI and wait for stage decision", X, 830)
node("d5", "", C, 940, "dec", 40, 40)
node("e", "Return run result", X + 40, 1030, "step", 160, 50)
node("z", "", C + 6, 1130, "final", 28, 28)
node("rj", "Reject admission", 20, 80, "stop", 200, 60)
node("z1", "", 106, 170, "final", 28, 28)
node("sp", "Block run and name the limit", 20, 250, "stop", 200, 60)
node("z2", "", 106, 340, "final", 28, 28)
node("rp", "Bounded repair within item and run budget", 720, 490, "step", 220, 80)
node("d6", "", 810, 620, "dec", 40, 40)
node("gp", "End run with gaps", 730, 720, "stop", 200, 60)
node("z3", "", 816, 820, "final", 28, 28)

edge("s", "d1"); edge("d1", "rj", "[another run active]"); edge("d1", "d2", "[else]")
edge("d2", "sp", "[limit reached]"); edge("d2", "w", "[else]"); edge("w", "st"); edge("st", "d3")
edge("d3", "rv", "[contract passed]"); edge("d3", "rp", "[else]"); edge("rp", "d6")
edge("d6", "st", "[budget left]"); edge("d6", "gp", "[else]")
edge("rv", "d4"); edge("d4", "rv", "[findings and rounds left]"); edge("d4", "pi", "[else]")
edge("pi", "d5"); edge("d5", "st", "[more stages]"); edge("d5", "e", "[else]")
edge("e", "z"); edge("rj", "z1"); edge("sp", "z2"); edge("gp", "z3")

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
loop = {("d4", "rv"): "exitX=1;exitY=0.5;entryX=1;entryY=0.5;",
        ("d6", "st"): "exitX=0;exitY=0.5;entryX=1;entryY=0.75;",
        ("d5", "st"): "exitX=0;exitY=0.5;entryX=0;entryY=0.5;"}
for n, (a, b, l) in enumerate(E):
    st = "edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=block;endFill=1;strokeColor=#333333;fontSize=12;labelBackgroundColor=#FFFFFF;" + loop.get((a, b), "")
    pts = {("d4", "rv"): [(590, 740), (590, 640)], ("d6", "st"): [(660, 640), (660, 445)]}.get((a, b))
    gx = ' x="-0.85"' if (a, b) == ("d6", "st") else ''
    geo = (f'<mxGeometry{gx} relative="1" as="geometry"><Array as="points">'
           + "".join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in pts) + '</Array></mxGeometry>') if pts else '<mxGeometry relative="1" as="geometry"/>'
    cells.append(f'<mxCell id="e{n}" value="{escape(l)}" style="{st}" edge="1" parent="1" source="{a}" target="{b}">{geo}</mxCell>')
xml = ('<mxfile><diagram id="flow" name="Flowchart"><mxGraphModel grid="0" page="0"><root>'
       + "".join(cells) + "</root></mxGraphModel></diagram></mxfile>")
open(sys.argv[1] if len(sys.argv) > 1 else "Flowchart-Research-Pipeline.drawio", "w").write(xml)
