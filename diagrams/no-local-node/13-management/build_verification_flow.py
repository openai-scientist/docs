"""Build the Report 2 verification and review flow as an editable draw.io file."""
import sys
from xml.sax.saxutils import escape

nodes = [  # id, label, x, y, w, h, style
    ("a", "Pick sprint task", 20, 60, 140, 60, "rounded=1"),
    ("b", "Implement with Claude Code", 200, 60, 160, 60, "rounded=1"),
    ("c", "Review AI output and write tests", 400, 60, 170, 60, "rounded=1"),
    ("d", "Open pull request to dev", 610, 60, 160, 60, "rounded=1"),
    ("e", "Peer review by another member", 610, 190, 160, 60, "rounded=1"),
    ("f", "CI passes?", 420, 180, 130, 80, "rhombus"),
    ("g", "Merge to dev", 220, 190, 140, 60, "rounded=1"),
    ("h", "Pull request dev to main, CI and deploy", 20, 300, 180, 60, "rounded=1"),
    ("i", "Sprint demo with supervisor", 260, 300, 180, 60, "rounded=1;fillColor=#FFE8E1"),
]
edges = [("a", "b", ""), ("b", "c", ""), ("c", "d", ""), ("d", "e", ""), ("e", "f", ""),
         ("f", "g", "yes"), ("f", "c", "no"), ("g", "h", ""), ("h", "i", "")]
base = "whiteSpace=wrap;html=1;fontFamily=Calibri;fontSize=13;strokeColor=#333333;"
cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
for i, l, x, y, w, h, s in nodes:
    fill = "" if "fillColor" in s else "fillColor=#FFFFFF;"
    cells.append(f'<mxCell id="{i}" value="{escape(l)}" style="{s};{base}{fill}" vertex="1" parent="1">'
                 f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
for k, (s, t, l) in enumerate(edges):
    cells.append(f'<mxCell id="e{k}" value="{l}" style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;'
                 f'fontFamily=Calibri;fontSize=12;endArrow=block;strokeColor=#555555;" edge="1" parent="1" source="{s}" target="{t}">'
                 f'<mxGeometry relative="1" as="geometry"/></mxCell>')
xml = ('<mxfile><diagram name="Verification Flow"><mxGraphModel dx="800" dy="400" grid="1" gridSize="10">'
       '<root>' + "".join(cells) + '</root></mxGraphModel></diagram></mxfile>')
open(sys.argv[1], "w").write(xml)
