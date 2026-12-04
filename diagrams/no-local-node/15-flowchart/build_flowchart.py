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
node("s", "Start research run", X + 40, 20, "term", 160, 50)
node("d1", "Another run active?", X + 20, 110, "dec", 200, 90)
node("d2", "Monthly budget at 100%?", X + 20, 250, "dec", 200, 90)
node("w", "Write Research Run, pipeline and first EngineCommand", X, 390)
node("st", "Run configured stage and check stage contract", X, 500)
node("d3", "Contract passed?", X + 20, 610, "dec", 200, 90)
node("rv", "Independent review of artifact version", X, 750)
node("d4", "Blocking findings and rounds left?", X + 20, 860, "dec", 200, 100)
node("pi", "Consult AI PI and wait for stage decision", X, 1010)
node("d5", "More stages?", X + 20, 1120, "dec", 200, 90)
node("e", "Return run result", X + 40, 1260, "term", 160, 50)
node("rj", "Reject admission", 20, 125, "stop", 200, 60)
node("sp", "Block run and create spending decision", 20, 265, "stop", 200, 60)
node("rp", "Bounded repair within item and run budget", 640, 615, "step", 220, 80)
node("d6", "Budget left?", 650, 750, "dec", 200, 90)
node("gp", "End run with gaps", 650, 890, "stop", 200, 60)

edge("s", "d1"); edge("d1", "rj", "Yes"); edge("d1", "d2", "No")
edge("d2", "sp", "Yes"); edge("d2", "w", "No"); edge("w", "st"); edge("st", "d3")
edge("d3", "rv", "Yes"); edge("d3", "rp", "No"); edge("rp", "d6")
edge("d6", "st", "Yes"); edge("d6", "gp", "No")
edge("rv", "d4"); edge("d4", "rv", "Yes, revise"); edge("d4", "pi", "No")
edge("pi", "d5"); edge("d5", "st", "Yes"); edge("d5", "e", "No")

STY = {
 "term": "rounded=1;arcSize=50;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#333333;fontSize=13;fontStyle=1;",
 "step": "rounded=1;arcSize=10;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#333333;fontSize=13;",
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
    st = "edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=block;endFill=1;strokeColor=#333333;fontSize=12;" + loop.get((a, b), "")
    pts = {("d4", "rv"): [(590, 910), (590, 780)], ("d6", "st"): [(600, 795), (600, 545)]}.get((a, b))
    gx = ' x="-0.85"' if (a, b) == ("d6", "st") else ''
    geo = (f'<mxGeometry{gx} relative="1" as="geometry"><Array as="points">'
           + "".join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in pts) + '</Array></mxGeometry>') if pts else '<mxGeometry relative="1" as="geometry"/>'
    cells.append(f'<mxCell id="e{n}" value="{escape(l)}" style="{st}" edge="1" parent="1" source="{a}" target="{b}">{geo}</mxCell>')
xml = ('<mxfile><diagram id="flow" name="Flowchart"><mxGraphModel grid="0" page="0"><root>'
       + "".join(cells) + "</root></mxGraphModel></diagram></mxfile>")
open(sys.argv[1] if len(sys.argv) > 1 else "Flowchart-Research-Pipeline.drawio", "w").write(xml)
