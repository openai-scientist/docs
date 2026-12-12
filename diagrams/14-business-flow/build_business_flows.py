"""Build the Report 3 business flow activity diagrams (swimlanes) as editable draw.io files.

Usage: build_business_flows.py <out_dir>
Each flow lists lanes (top to bottom) and nodes placed by lane and column.
Node kinds: start, end, act (action), dec (decision). Edges carry optional labels.
"""
import os
import sys
from xml.sax.saxutils import escape

# Marker for a guard placed above its edge, next to the decision, when the edge is too short.
# Optional two numbers after it shift the label (x, y) from the decision corner.
LABEL_ABOVE = "LABEL_ABOVE"

FLOWS = {
    "Business-Flow-Overall": {
        "lanes": ["Researcher / Project Manager", "System", "Reviewer / Project Manager"],
        "nodes": [
            ("s", 0, 0, "", "start"),
            ("a", 0, 1, "Create or select a Research Case", "act"),
            ("b", 1, 2, "Has access? BR-02", "dec", -45),
            ("c", 1, 3, "Active run? BR-09", "dec", -45),
            ("d", 1, 4, "Budget left? BR-56", "dec", -45),
            ("r", 1, 3, "Reject the Research Run", "act", 50),
            ("z2", 1, 3, "", "end", 115),
            ("e", 1, 5, "Run the five research stages, BR-08", "act", -45),
            ("f", 0, 6, "Answer pinned decisions and accept artifacts", "act"),
            ("g", 2, 7, "Review and approve the Release manifest", "act"),
            ("h", 0, 8, "Share the approved Release manifest, BR-61", "act"),
            ("i", 1, 9, "End the Research Run with its outcome, BR-14", "act"),
            ("z", 1, 10, "", "end"),
        ],
        "lane_h": 260,
        "edges": [("s", "a", ""), ("a", "b", ""), ("b", "c", "[has access]", LABEL_ABOVE), ("b", "r", "[else]", "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0;entryY=0.5;"), ("c", "d", "[else]", LABEL_ABOVE),
                  ("c", "r", "[active run]", "exitX=0.5;exitY=1;exitDx=0;exitDy=0;"), ("d", "e", "[budget left]", LABEL_ABOVE), ("d", "r", "[else]", "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=1;entryY=0.5;"),
                  ("r", "z2", "", "exitX=0.5;exitY=1;exitDx=0;exitDy=0;"), ("e", "f", ""), ("f", "g", ""),
                  ("g", "h", ""), ("h", "i", ""), ("i", "z", "")],
    },
    "Business-Flow-WF-01": {
        "lanes": ["Researcher", "System", "Reviewer"],
        "nodes": [
            ("s", 0, 0, "", "start"),
            ("a", 0, 1, "Start a Research Run from a Research Case", "act"),
            ("b", 1, 2, "Access, dataset, run limit and budget OK?", "dec", -45),
            ("r", 1, 3, "Reject the run", "act", 60),
            ("z2", 1, 4, "", "end", 60),
            ("c", 1, 4, "Assess the dataset and suggest directions", "act", -45),
            ("d", 0, 5, "Develop questions and hypotheses with AI agents", "act"),
            ("e", 1, 6, "Support experiment design and method selection", "act", -45),
            ("f", 0, 7, "Confirmatory testing needed?", "dec"),
            ("g", 0, 8, "Review and lock the protocol", "act"),
            ("h", 1, 9, "Execute analyses and evaluate evidence", "act", -45),
            ("i", 2, 10, "Review the research outputs independently", "act"),
            ("j", 1, 11, "Assemble the Research Package in the Results Workspace", "act", -45),
            ("z", 1, 12, "", "end", -45),
        ],
        "edges": [("s", "a", ""), ("a", "b", ""), ("b", "r", "[check failed]", "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0;entryY=0.5;"), ("b", "c", "[all checks pass]"), ("r", "z2", ""),
                  ("c", "d", ""), ("d", "e", ""), ("e", "f", "", "entryX=0;entryY=0.5;entryDx=0;entryDy=0;"), ("f", "g", "[confirmatory]", LABEL_ABOVE),
                  ("f", "h", "[exploratory]", "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;"), ("g", "h", ""), ("h", "i", ""), ("i", "j", ""), ("j", "z", "")],
    },
    "Business-Flow-WF-02": {
        "lanes": ["Researcher / Project Manager", "System", "AI Principal Investigator"],
        "nodes": [
            ("s", 1, 0, "", "start"),
            ("a", 1, 1, "Record the item in the Decision Inbox", "act"),
            ("b", 1, 2, "Pinned or mandatory human approval?", "dec"),
            ("c", 2, 3, "Autopilot, user away and within authority?", "dec"),
            ("e", 2, 4, "Make a provisional decision", "act"),
            ("d", 0, 4, "Decide, review or approve the item", "act"),
            ("f", 1, 5, "Record the decision or approval", "act"),
            ("g", 1, 6, "Method change after the protocol lock?", "dec", -45),
            ("x", 1, 7, "Record a deviation with its reason", "act", 60),
            ("h", 1, 8, "Continue dependent activities", "act", -45),
            ("z", 1, 9, "", "end", -45),
        ],
        "edges": [("s", "a", ""), ("a", "b", ""), ("b", "d", "[approval required]"), ("b", "c", "[else]", "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0;entryY=0.5;"),
                  ("c", "e", "[within authority]", LABEL_ABOVE, -10, -58), ("c", "d", "[else]", "exitX=0.5;exitY=0;exitDx=0;exitDy=0;entryX=0;entryY=0.75;"),
                  ("d", "f", ""), ("e", "f", ""), ("f", "g", ""), ("g", "x", "[changed after lock]", "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0;entryY=0.5;"),
                  ("g", "h", "[else]"), ("x", "h", "", "exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0.5;entryY=1;"), ("h", "z", "")],
    },
    "Business-Flow-WF-03": {
        "lanes": ["Researcher / Project Manager", "Reviewer / Project Manager", "System"],
        "nodes": [
            ("s", 0, 0, "", "start"),
            ("a", 0, 1, "Select accepted outputs to share", "act"),
            ("b", 2, 2, "Prepare the Run Package and Release Manifest", "act"),
            ("c", 1, 3, "Review the proposed release", "act"),
            ("d", 2, 4, "Record the decision and the Approval", "act"),
            ("f", 2, 5, "Package contents changed?", "dec", -45),
            ("e", 0, 6, "Request sharing", "act"),
            ("g", 2, 7, "Approval matches the package version?", "dec", -45),
            ("i", 2, 8, "Create the Share Grant and record history", "act", -45),
            ("y", 2, 8, "Refuse sharing", "act", 60),
            ("z2", 2, 9, "", "end", 60),
            ("z", 2, 9, "", "end", -45),
        ],
        "edges": [("s", "a", ""), ("a", "b", ""), ("b", "c", ""), ("c", "d", ""), ("d", "f", ""),
                  ("f", "b", "[changed]", "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=1;"), ("f", "e", "[unchanged]"), ("e", "g", ""),
                  ("g", "i", "[matches]", LABEL_ABOVE, -12, -30), ("g", "y", "[mismatch]", "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;"), ("i", "z", ""), ("y", "z2", "")],
    },
}

HDR, COL, LANE_H, NW, NH = 150, 190, 220, 150, 70
BASE = "html=1;whiteSpace=wrap;fontFamily=Calibri;fontSize=12;strokeColor=#333333;"


def build(spec):
    lane_h = spec.get("lane_h", LANE_H)  # a flow may need taller lanes for a branch end node
    cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
    ncols = max(n[2] for n in spec["nodes"]) + 1
    width = HDR + ncols * COL + 20
    for i, lane in enumerate(spec["lanes"]):
        y = i * lane_h
        cells.append(f'<mxCell id="lane{i}" value="" style="{BASE}fillColor=#FFFFFF;" vertex="1" parent="1">'
                     f'<mxGeometry x="0" y="{y}" width="{width}" height="{lane_h}" as="geometry"/></mxCell>')
        cells.append(f'<mxCell id="hdr{i}" value="{escape(lane)}" style="{BASE}fillColor=#FFE8E1;fontStyle=1;" '
                     f'vertex="1" parent="1"><mxGeometry x="0" y="{y}" width="{HDR - 20}" height="{lane_h}" '
                     f'as="geometry"/></mxCell>')
    for nid, lane, col, label, kind, *dy in spec["nodes"]:
        cx, cy = HDR + col * COL + COL / 2, lane * lane_h + lane_h / 2 + (dy[0] if dy else 0)
        if kind in ("start", "end"):
            w = h = 28
            style = "ellipse;fillColor=#333333;" if kind == "start" else \
                "ellipse;shape=endState;fillColor=#333333;"
        elif kind == "dec":
            w, h = (180, 110) if len(label) > 28 else (150, 90)
            style = "rhombus;fillColor=#FFFFFF;fontSize=11;spacing=14;"
        else:
            w, h, style = NW, NH, "rounded=1;arcSize=20;fillColor=#FFFFFF;"
        cells.append(f'<mxCell id="{nid}" value="{escape(label).replace("? BR-", "?&lt;br&gt;BR-").replace(", BR-", ",&lt;br&gt;BR-")}" style="{BASE}{style}" vertex="1" parent="1">'
                     f'<mxGeometry x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" as="geometry"/></mxCell>')
    for k, (s, t, label, *extra) in enumerate(spec["edges"]):
        above = bool(extra) and extra[0] == LABEL_ABOVE
        style = "" if above or not extra else extra[0]
        dx, dy = extra[1:3] if above and len(extra) == 3 else (4, -30)
        geometry = (f'<mxGeometry x="-1" relative="1" as="geometry"><mxPoint x="{dx}" y="{dy}" as="offset"/></mxGeometry>'
                    if above else '<mxGeometry relative="1" as="geometry"/>')
        cells.append(f'<mxCell id="e{k}" value="{escape(label)}" style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;'
                     f'fontFamily=Calibri;fontSize=11;endArrow=block;strokeColor=#555555;labelBackgroundColor=#FFFFFF;{style}" '
                     f'edge="1" parent="1" source="{s}" target="{t}">{geometry}</mxCell>')
    return ('<mxfile><diagram name="Business Flow"><mxGraphModel grid="1" gridSize="10"><root>'
            + "".join(cells) + '</root></mxGraphModel></diagram></mxfile>')


out = sys.argv[1]
for name, spec in FLOWS.items():
    with open(os.path.join(out, name + ".drawio"), "w") as f:
        f.write(build(spec))
