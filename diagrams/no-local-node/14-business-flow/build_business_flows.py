"""Build the Report 3 business flow activity diagrams (swimlanes) as editable draw.io files.

Usage: build_business_flows.py <out_dir>
Each flow lists lanes (top to bottom) and nodes placed by lane and column.
Node kinds: start, end, act (action), dec (decision). Edges carry optional labels.
"""
import os
import sys
from xml.sax.saxutils import escape

FLOWS = {
    "Business-Flow-Overall": {
        "lanes": ["Researcher / Project Manager", "System", "Reviewer / Project Manager"],
        "nodes": [
            ("s", 0, 0, "", "start"),
            ("a", 0, 1, "Create or select a Research Case", "act"),
            ("b", 1, 2, "Has access? BR-02", "dec", -45),
            ("c", 1, 3, "Active run? BR-09", "dec", -45),
            ("d", 1, 4, "Budget left? BR-56", "dec", -45),
            ("r", 1, 3, "Reject the Research Run", "act", 65),
            ("e", 1, 5, "Run the five research stages, BR-08", "act", -45),
            ("f", 0, 6, "Answer pinned decisions and accept artifacts", "act"),
            ("g", 2, 7, "Review and approve the Release manifest", "act"),
            ("h", 0, 8, "Share the approved Release manifest, BR-61", "act"),
            ("i", 1, 9, "End the Research Run with its outcome, BR-14", "act"),
            ("z", 1, 10, "", "end"),
        ],
        "edges": [("s", "a", ""), ("a", "b", ""), ("b", "c", "yes"), ("b", "r", "no", "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0;entryY=0.5;"), ("c", "d", "no"),
                  ("c", "r", "yes", "exitX=0.5;exitY=1;exitDx=0;exitDy=0;"), ("d", "e", "yes"), ("d", "r", "no", "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=1;entryY=0.5;"), ("e", "f", ""), ("f", "g", ""),
                  ("g", "h", ""), ("h", "i", ""), ("i", "z", "")],
    },
    "Business-Flow-WF-01": {
        "lanes": ["Researcher / Project Manager", "System"],
        "nodes": [
            ("s", 0, 0, "", "start"),
            ("a", 0, 1, "Start a Research Run from a Research Case", "act"),
            ("b", 1, 2, "Active run in project? BR-09", "dec", -45),
            ("r", 1, 3, "Reject the new run", "act", 60),
            ("c", 1, 4, "Run the five research stages, BR-08", "act"),
            ("d", 0, 5, "Confirm structure, select hypotheses, accept outputs", "act"),
            ("e", 1, 6, "Create DatasetSnapshot, HypothesisSet, AnalysisPlan, EvidenceBundle, PaperPack", "act"),
            ("f", 1, 7, "Create the Release manifest, BR-59", "act"),
            ("z", 1, 8, "", "end"),
        ],
        "edges": [("s", "a", ""), ("a", "b", ""), ("b", "r", "yes", "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0;entryY=0.5;"), ("b", "c", "no"), ("c", "d", ""),
                  ("d", "e", ""), ("e", "f", ""), ("f", "z", "")],
    },
    "Business-Flow-WF-02": {
        "lanes": ["Researcher / Project Manager", "System", "AI Principal Investigator"],
        "nodes": [
            ("s", 1, 0, "", "start"),
            ("a", 1, 1, "Create a Decision Inbox item, BR-25", "act"),
            ("b", 1, 2, "Pinned action? BR-23", "dec"),
            ("c", 2, 3, "Provisional decision when Autopilot and user away, BR-27", "act"),
            ("d", 0, 3, "Answer or review the item", "act"),
            ("e", 0, 4, "Lock the AnalysisPlan, BR-44", "act"),
            ("f", 1, 5, "Later method change? BR-45", "dec", -45),
            ("g", 1, 6, "Record a deviation", "act", 60),
            ("h", 1, 7, "Start confirmatory execution", "act", -45),
            ("z", 1, 8, "", "end", -45),
        ],
        "edges": [("s", "a", ""), ("a", "b", ""), ("b", "d", "yes"), ("b", "c", "no"), ("c", "e", ""),
                  ("d", "e", ""), ("e", "f", ""), ("f", "g", "yes", "exitX=0.5;exitY=1;exitDx=0;exitDy=0;"), ("f", "h", "no"), ("g", "h", ""),
                  ("h", "z", "")],
    },
    "Business-Flow-WF-03": {
        "lanes": ["Researcher / Project Manager", "Reviewer / Project Manager", "System"],
        "nodes": [
            ("s", 2, 0, "", "start"),
            ("a", 2, 1, "Create the Release manifest, BR-59", "act"),
            ("b", 1, 2, "Review the Release manifest", "act"),
            ("c", 1, 3, "Approval required? BR-60", "dec"),
            ("p", 1, 4, "Approve the Release manifest", "act"),
            ("d", 2, 5, "Accepted content changed? BR-75", "dec"),
            ("e", 0, 6, "Request sharing", "act"),
            ("f", 2, 7, "Approved and authorized? BR-61", "dec", -45),
            ("g", 2, 8, "Create share grant and record history", "act", -45),
            ("x", 2, 8, "Reject sharing", "act", 60),
            ("z", 2, 9, "", "end", -45),
        ],
        "edges": [("s", "a", ""), ("a", "b", ""), ("b", "c", ""), ("c", "p", "yes"), ("c", "d", "no", "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0;entryY=0.5;"),
                  ("p", "d", ""), ("d", "a", "yes", "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=1;"), ("d", "e", "no"), ("e", "f", ""), ("f", "g", "yes"),
                  ("f", "x", "no", "exitX=0.5;exitY=1;exitDx=0;exitDy=0;"), ("g", "z", "")],
    },
}

HDR, COL, LANE_H, NW, NH = 150, 190, 220, 150, 70
BASE = "html=1;whiteSpace=wrap;fontFamily=Calibri;fontSize=12;strokeColor=#333333;"


def build(spec):
    cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
    ncols = max(n[2] for n in spec["nodes"]) + 1
    width = HDR + ncols * COL + 20
    for i, lane in enumerate(spec["lanes"]):
        y = i * LANE_H
        cells.append(f'<mxCell id="lane{i}" value="" style="{BASE}fillColor=#FFFFFF;" vertex="1" parent="1">'
                     f'<mxGeometry x="0" y="{y}" width="{width}" height="{LANE_H}" as="geometry"/></mxCell>')
        cells.append(f'<mxCell id="hdr{i}" value="{escape(lane)}" style="{BASE}fillColor=#FFE8E1;fontStyle=1;" '
                     f'vertex="1" parent="1"><mxGeometry x="0" y="{y}" width="{HDR - 20}" height="{LANE_H}" '
                     f'as="geometry"/></mxCell>')
    for nid, lane, col, label, kind, *dy in spec["nodes"]:
        cx, cy = HDR + col * COL + COL / 2, lane * LANE_H + LANE_H / 2 + (dy[0] if dy else 0)
        if kind in ("start", "end"):
            w = h = 28
            style = "ellipse;fillColor=#333333;" if kind == "start" else \
                "ellipse;shape=doubleEllipse;fillColor=#333333;"
        elif kind == "dec":
            w, h, style = 150, 90, "rhombus;fillColor=#FFFFFF;fontSize=11;"
        else:
            w, h, style = NW, NH, "rounded=1;arcSize=20;fillColor=#FFFFFF;"
        cells.append(f'<mxCell id="{nid}" value="{escape(label).replace("? BR-", "?&lt;br&gt;BR-").replace(", BR-", ",&lt;br&gt;BR-")}" style="{BASE}{style}" vertex="1" parent="1">'
                     f'<mxGeometry x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" as="geometry"/></mxCell>')
    for k, (s, t, label, *extra) in enumerate(spec["edges"]):
        cells.append(f'<mxCell id="e{k}" value="{label}" style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;'
                     f'fontFamily=Calibri;fontSize=11;endArrow=block;strokeColor=#555555;labelBackgroundColor=#FFFFFF;{extra[0] if extra else ''}" '
                     f'edge="1" parent="1" source="{s}" target="{t}"><mxGeometry relative="1" as="geometry"/></mxCell>')
    return ('<mxfile><diagram name="Business Flow"><mxGraphModel grid="1" gridSize="10"><root>'
            + "".join(cells) + '</root></mxGraphModel></diagram></mxfile>')


out = sys.argv[1]
for name, spec in FLOWS.items():
    with open(os.path.join(out, name + ".drawio"), "w") as f:
        f.write(build(spec))
