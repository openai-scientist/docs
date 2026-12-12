"""Build the Workspace state machines (object life, stage handoff, agent session).

Sources in the LOGOS repo, services/management/src/management/workspace:
objects.py (ALLOWED), handoff.py (DECISIONS, OPEN), router.py and turns.py (session status).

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
        ("c", "choice", "", 62, 130),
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
        ("s", "c", "create_object", "", (0, 0)),
        ("c", "draft", "[status = draft]", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;", (0, 0)),
        ("c", "proposed", "[status = proposed]", "exitX=1;exitY=0.5;entryX=0.5;entryY=0;", (0, -10)),
        ("c", "committed", "[else]", "exitX=0.5;exitY=0;entryX=0.5;entryY=0;", (0, -10)),
        ("draft", "proposed", "transition [to = proposed]", "exitX=1;exitY=0.5;entryX=0;entryY=0.5;", (0, -12)),
        ("proposed", "approved", "decide_request [approve]", "exitX=1;exitY=0.5;entryX=0;entryY=0.5;", (0, 0)),
        ("proposed", "rejected", "decide_request [else]", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;", (0, 0)),
        ("off", "superseded", "_became_official [newer version]", "exitX=1;exitY=0.5;entryX=0;entryY=0.5;", (0, -12)),
        ("rejected", "z1", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;", (0, 0)),
        ("superseded", "z2", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;", (0, 0)),
    ]),
    ("Stage Handoff", [
        ("s", "start", "", 276, 40),
        ("submitted", "state", "submitted", 240, 130, 100, 40),
        ("c", "choice", "", 272, 240),
        ("changes", "state", "changes_requested", 20, 238, 140, 40),
        ("rejected", "state", "rejected", 460, 238, 100, 40),
        ("approved", "state", "approved", 240, 350, 100, 40),
        ("declined", "state", "declined", 460, 350, 100, 40),
        ("accepted", "state", "accepted", 240, 470, 100, 40),
        ("z1", "end", "", 276, 580),
        ("z2", "end", "", 640, 244),
        ("z3", "end", "", 640, 356),
    ], [
        ("s", "submitted", "send_handoff", "", (0, 0)),
        ("submitted", "c", "decide_handoff", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;", (0, 0)),
        ("c", "approved", "[decision = approve]", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;", (0, 0)),
        ("c", "rejected", "[decision = reject]", "exitX=1;exitY=0.5;entryX=0;entryY=0.5;", (0, -12)),
        ("c", "changes", "[else]", "exitX=0;exitY=0.5;entryX=1;entryY=0.5;", (0, -12)),
        ("changes", "submitted", "edit_handoff", "exitX=0.5;exitY=0;entryX=0;entryY=0.5;", (0, 0)),
        ("approved", "accepted", "accept_handoff / create question workspace",
         "exitX=0.5;exitY=1;entryX=0.5;entryY=0;", (0, 0)),
        ("approved", "declined", "decline_handoff", "exitX=1;exitY=0.5;entryX=0;entryY=0.5;", (0, -12)),
        ("accepted", "z1", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;", (0, 0)),
        ("rejected", "z2", "", "exitX=1;exitY=0.5;entryX=0;entryY=0.5;", (0, 0)),
        ("declined", "z3", "", "exitX=1;exitY=0.5;entryX=0;entryY=0.5;", (0, 0)),
    ]),
    ("Agent Session", [
        ("s", "start", "", 106, 40),
        ("idle", "state", "idle", 40, 130, 160, 40),
        ("running", "state", "running", 40, 290, 160, 40),
        ("c", "choice", "", 102, 420),
        ("waiting", "state", "waiting_approval", 320, 418, 140, 40),
    ], [
        ("s", "idle", "open_session", "", (0, 0)),
        ("idle", "running", "send_turn", "exitX=0.25;exitY=1;entryX=0.25;entryY=0;", (-40, 0)),
        ("running", "idle", "cancel_turn", "exitX=0.75;exitY=0;entryX=0.75;entryY=1;", (44, 0)),
        ("running", "c", "turn ends", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;", (0, 0)),
        ("c", "waiting", "[call waits for approval]", "exitX=1;exitY=0.5;entryX=0;entryY=0.5;", (0, -12)),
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
        geo += "</mxGeometry>"
        out.append(f'<mxCell id="e{k}" value="{escape(label)}" style="{EDGE}{ports}" edge="1" parent="1" '
                   f'source="{a}" target="{b}">{geo}</mxCell>')
    body = "".join(out)
    return (f'<diagram id="{name.replace(" ", "-").lower()}" name="{name}"><mxGraphModel grid="1" gridSize="10" '
            f'page="1" pageWidth="1000" pageHeight="700" background="#ffffff"><root>{body}</root></mxGraphModel></diagram>')


def main():
    out = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "State-Machine-Workspace.drawio")
    out.write_text('<mxfile host="drawio">' + "".join(page(*p) for p in PAGES) + "</mxfile>\n")
    print(out)


if __name__ == "__main__":
    main()
