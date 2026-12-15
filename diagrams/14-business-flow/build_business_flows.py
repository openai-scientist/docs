"""Build the Report 7 Workspace business flow activity diagrams (swimlanes) as editable draw.io files.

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
    "Business-Flow-Experiment-Design": {
        "vertical": True,
        "lanes": ["Researcher", "System / Workspace Agent", "Project Manager"],
        "nodes": [
            ("s", 0, 0, "", "start"),
            ("a", 0, 1, "Open a design with the accepted question and data inputs", "act"),
            ("b", 1, 2, "Prepare the design and explain its nine steps", "act"),
            ("c", 0, 3, "Make the design decisions and write the conclusion statement", "act"),
            ("d", 1, 4, "Methodologist proposes values, Skeptic challenges them", "act"),
            ("e", 0, 5, "Accept or revise the proposed changes", "act"),
            ("f", 1, 6, "Run the sandbox dry run when the design requires it", "act"),
            ("g", 1, 7, "Independent Critic reviews the Protocol", "act"),
            ("h", 1, 8, "Ready to submit?", "dec", 80),
            ("i", 0, 9, "Submit the Protocol", "act"),
            ("j", 2, 10, "Approve the Protocol?", "dec"),
            ("k", 1, 11, "Lock the Protocol at its version and hash", "act"),
            ("r", 2, 11, "Return it with a reason", "act"),
            ("z", 1, 12, "", "end"),
            ("zr", 2, 12, "", "end"),
        ],
        "edges": [("s", "a", ""),
                  ("a", "b", "", "exitX=1;exitY=0.5;entryX=0.5;entryY=0;"),
                  ("b", "c", "", "exitX=0;exitY=0.5;entryX=0.5;entryY=0;"),
                  ("c", "d", "", "exitX=0.5;exitY=1;entryX=0;entryY=0.5;"),
                  ("d", "e", "", "exitX=0.5;exitY=1;entryX=1;entryY=0.5;"),
                  ("e", "f", "", "exitX=0.5;exitY=1;entryX=0;entryY=0.5;"),
                  ("f", "g", ""), ("g", "h", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;"),
                  ("h", "i", "[ready]", "exitX=0;exitY=0.5;entryX=0.5;entryY=0;"),
                  ("h", "c", "[else]", "exitX=1;exitY=0.5;entryX=1;entryY=0.5;"),
                  ("i", "j", "", "exitX=1;exitY=0.5;entryX=0.5;entryY=0;"),
                  ("j", "k", "[approve]", "exitX=0;exitY=0.5;entryX=0.5;entryY=0;"),
                  ("j", "r", "[else]"),
                  ("k", "z", ""), ("r", "zr", "")],
    },
    "Business-Flow-WF-01": {
        "vertical": True, "large": True,
        "row_h": 92,
        "lanes": ["Researcher", "System", "Project Manager"],
        "nodes": [
            ("s", 0, 0, "", "start"),
            ("a", 0, 1, "Data Workspace: prepare data and publish the data handoff", "act"),
            ("b", 0, 2, "Requester submits a Link for the data handoff", "act"),
            ("c", 2, 2, "Approve the Link at its data version and hash", "act"),
            ("d", 0, 3, "Requester accepts the Link to the Question Workspace", "act"),
            ("e", 0, 4, "Question and Hypothesis Workspace: frame questions and hypotheses", "act"),
            ("f", 0, 5, "Requester submits a Link for the question handoff", "act"),
            ("g", 2, 5, "Approve the Link at its question version and hash", "act"),
            ("h", 0, 6, "Requester accepts the Link to the Design Workspace", "act"),
            ("i", 0, 7, "Experiment Design Workspace: develop and submit the Protocol", "act"),
            ("j", 2, 7, "Review and lock the Protocol", "act"),
            ("k", 0, 8, "Requester submits a Link for the locked Protocol", "act"),
            ("l", 2, 8, "Approve the Link at its Protocol version and hash", "act"),
            ("m", 0, 9, "Requester accepts the Link to the Execution Workspace", "act"),
            ("n", 1, 10, "Execution Workspace: run the development runs from the locked Protocol", "act"),
            ("o", 1, 11, "Open the sealed holdout once and read each hypothesis family", "act"),
            ("p", 0, 11, "Write the conclusions and assemble the research package", "act"),
            ("z", 0, 12, "", "end"),
        ],
        "edges": [("s", "a", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;"),
                  ("a", "b", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;"),
                  ("b", "c", "", "exitX=1;exitY=0.5;entryX=0;entryY=0.5;"),
                  ("c", "d", "", "exitX=0.5;exitY=1;entryX=1;entryY=0.5;"),
                  ("d", "e", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;"),
                  ("e", "f", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;"),
                  ("f", "g", "", "exitX=1;exitY=0.5;entryX=0;entryY=0.5;"),
                  ("g", "h", "", "exitX=0.5;exitY=1;entryX=1;entryY=0.5;"),
                  ("h", "i", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;"),
                  ("i", "j", "", "exitX=1;exitY=0.5;entryX=0;entryY=0.5;"),
                  ("j", "k", "", "exitX=0.25;exitY=1;entryX=0.5;entryY=0;"),
                  ("k", "l", "", "exitX=1;exitY=0.5;entryX=0;entryY=0.5;"),
                  ("l", "m", "", "exitX=0.5;exitY=1;entryX=1;entryY=0.5;"),
                  ("m", "n", "", "exitX=0.5;exitY=1;entryX=0;entryY=0.5;"),
                  ("n", "o", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;"),
                  ("o", "p", "", "exitX=0;exitY=0.5;entryX=1;entryY=0.5;"),
                  ("p", "z", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;")],
    },
    "Business-Flow-WF-02": {
        "vertical": True, "large": True,
        "lane_ws": [270, 450, 270],
        "lanes": ["Researcher", "System", "Workspace Agent / Critic"],
        "nodes": [
            ("s", 0, 0, "", "start"),
            ("a", 0, 1, "At data intake, decide on holdout before inspection", "act"),
            ("b", 1, 2, "Holdout reserved?", "dec"),
            ("c", 1, 3, "Seal holdout before any look", "act", -112, 200),
            ("d", 1, 3, "Record exploratory use without a holdout", "act", 112, 200),
            ("merge", 1, 4, "", "dec"),
            ("e", 2, 5, "Propose a Workspace change", "act"),
            ("f", 1, 6, "Preview impact and affected versions", "act"),
            ("g", 0, 7, "Approve the change?", "dec"),
            ("r", 0, 8, "Reject the proposal", "act"),
            ("zr", 0, 9, "", "end"),
            ("h", 1, 7, "Apply approved change as a new version", "act"),
            ("i", 2, 8, "Critic reviews the saved version independently", "act"),
            ("j", 1, 9, "Open review blockers?", "dec"),
            ("k", 1, 10, "Hold output for revision", "act", 112, 200),
            ("z2", 1, 11, "", "end", 112),
            ("l", 1, 10, "Record review and preserve holdout protection", "act", -112, 200),
            ("z", 1, 11, "", "end", -112),
        ],
        "edges": [("s", "a", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;"),
                  ("a", "b", "", "exitX=1;exitY=0.5;entryX=0.5;entryY=0;"),
                  ("b", "c", "[reserved]", "exitX=0;exitY=0.5;entryX=0.5;entryY=0;"),
                  ("b", "d", "[else]", "exitX=1;exitY=0.5;entryX=0.5;entryY=0;"),
                  ("c", "merge", "", "exitX=0.5;exitY=1;entryX=0;entryY=0.5;"),
                  ("d", "merge", "", "exitX=0.5;exitY=1;entryX=1;entryY=0.5;"),
                  ("merge", "e", "", "exitX=0.5;exitY=1;entryX=0;entryY=0.5;"),
                  ("e", "f", "", "exitX=0.5;exitY=1;entryX=1;entryY=0.5;"),
                  ("f", "g", "", "exitX=0;exitY=0.5;entryX=0.5;entryY=0;"),
                  ("g", "h", "[approved]", "exitX=1;exitY=0.5;entryX=0;entryY=0.5;"),
                  ("g", "r", "[else]", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;"),
                  ("r", "zr", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;"),
                  ("h", "i", "", "exitX=1;exitY=0.5;entryX=0.5;entryY=0;"),
                  ("i", "j", "", "exitX=0;exitY=0.5;entryX=0.5;entryY=0;"),
                  ("j", "k", "[blockers]", "exitX=1;exitY=0.5;entryX=0.5;entryY=0;"),
                  ("j", "l", "[else]", "exitX=0;exitY=0.5;entryX=0.5;entryY=0;"),
                  ("k", "z2", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;"),
                  ("l", "z", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;")],
    },
    "Business-Flow-WF-03": {
        "vertical": True, "large": True,
        "lane_ws": [270, 270, 450],
        "lanes": ["Researcher / Project Manager", "Reviewer / Project Manager", "System"],
        "nodes": [
            ("s", 0, 0, "", "start"),
            ("a", 0, 1, "Select accepted Workspace products to share", "act"),
            ("b", 2, 2, "Prepare Workspace products and the Release Manifest", "act"),
            ("c", 1, 3, "Review the proposed Workspace release", "act"),
            ("d", 2, 4, "Record the release decision and the Approval", "act"),
            ("f", 2, 5, "Product contents changed?", "dec"),
            ("e", 0, 6, "Request sharing", "act"),
            ("g", 2, 7, "Approved version still matches?", "dec"),
            ("i", 2, 8, "Create the Share Grant and record history", "act", -112, 200),
            ("y", 2, 8, "Refuse sharing", "act", 112, 200),
            ("z2", 2, 9, "", "end", 112),
            ("z", 2, 9, "", "end", -112),
        ],
        "edges": [("s", "a", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;"),
                  ("a", "b", "", "exitX=1;exitY=0.5;entryX=0.5;entryY=0;"),
                  ("b", "c", "", "exitX=0;exitY=0.5;entryX=0.5;entryY=0;"),
                  ("c", "d", "", "exitX=0.5;exitY=1;entryX=0;entryY=0.5;"),
                  ("d", "f", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;"),
                  ("f", "b", "[changed]", "exitX=1;exitY=0.5;entryX=1;entryY=0.5;", [(940, 622), (940, 310)]),
                  ("f", "e", "[else]", "exitX=0;exitY=0.5;entryX=0.5;entryY=0;"),
                  ("e", "g", "", "exitX=1;exitY=0.5;entryX=0.5;entryY=0;"),
                  ("g", "i", "[valid]", "exitX=0;exitY=0.5;entryX=0.5;entryY=0;"),
                  ("g", "y", "[else]", "exitX=1;exitY=0.5;entryX=0.5;entryY=0;"),
                  ("i", "z", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;"),
                  ("y", "z2", "", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;")],
    },
}

HDR, COL, LANE_H, NW, NH = 150, 190, 220, 150, 70
BASE = "html=1;whiteSpace=wrap;fontFamily=Calibri;fontSize=12;strokeColor=#333333;"


def build(spec):
    lane_h = spec.get("lane_h", LANE_H)  # a flow may need taller lanes for a branch end node
    if spec.get("vertical"):
        return build_vertical(spec)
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


def build_vertical(spec):
    """Same flow with lanes as columns and time running down, to fit a portrait page."""
    row_h, hdr = spec.get("row_h", 104 if spec.get("large") else 120), 50
    large = spec.get("large")  # bigger text, readable once scaled to the report page width
    widths = spec.get("lane_ws") or [300] * len(spec["lanes"])
    left = [sum(widths[:i]) for i in range(len(widths))]
    base = BASE.replace("fontSize=12", "fontSize=16") if large else BASE
    label_size = 15 if large else 11
    cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
    nrows = max(n[2] for n in spec["nodes"]) + 1
    height = hdr + nrows * row_h + 20
    for i, lane in enumerate(spec["lanes"]):
        x, lane_w = left[i], widths[i]
        cells.append(f'<mxCell id="lane{i}" value="" style="{base}fillColor=#FFFFFF;" vertex="1" parent="1">'
                     f'<mxGeometry x="{x}" y="0" width="{lane_w}" height="{height}" as="geometry"/></mxCell>')
        cells.append(f'<mxCell id="hdr{i}" value="{escape(lane)}" style="{base}fillColor=#FFE8E1;fontStyle=1;" '
                     f'vertex="1" parent="1"><mxGeometry x="{x}" y="0" width="{lane_w}" height="{hdr}" '
                     f'as="geometry"/></mxCell>')
    for nid, lane, row, label, kind, *opt in spec["nodes"]:
        cx, cy = left[lane] + widths[lane] / 2 + (opt[0] if opt else 0), hdr + row * row_h + row_h / 2
        if kind in ("start", "end"):
            w = h = 28
            style = "ellipse;fillColor=#333333;" if kind == "start" else "ellipse;shape=endState;fillColor=#333333;"
        elif not large:
            w, h, style = ((150, 90, "rhombus;fillColor=#FFFFFF;fontSize=11;spacing=14;") if kind == "dec" else
                           (220, 64, "rounded=1;arcSize=20;fillColor=#FFFFFF;"))
        elif kind == "dec":
            w, h = (200, 88) if label else (36, 36)  # a diamond without text is a merge node
            style = "rhombus;fillColor=#FFFFFF;fontSize=15;" + ("spacing=34;" if len(label) > 24 else "spacing=2;")
        else:
            w, h, style = (opt[1] if len(opt) > 1 else 246), 70, "rounded=1;arcSize=20;fillColor=#FFFFFF;spacing=8;"
        cells.append(f'<mxCell id="{nid}" value="{escape(label)}" style="{base}{style}" vertex="1" parent="1">'
                     f'<mxGeometry x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" as="geometry"/></mxCell>')
    for k, (s, t, label, *extra) in enumerate(spec["edges"]):
        style = extra[0] if extra else ""
        points = "".join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in extra[1]) if len(extra) > 1 else ""
        inner = f'<Array as="points">{points}</Array>' if points else ""
        if large and label and ("exitY=1" in style or not style):  # short downward edge: label beside it
            inner += '<mxPoint x="26" y="0" as="offset"/>'
        geometry = ('<mxGeometry relative="1" as="geometry"' + (f'>{inner}</mxGeometry>' if inner else '/>'))
        cells.append(f'<mxCell id="e{k}" value="{escape(label)}" style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;'
                     f'fontFamily=Calibri;fontSize={label_size};endArrow=block;strokeColor=#555555;labelBackgroundColor=#FFFFFF;{style}" '
                     f'edge="1" parent="1" source="{s}" target="{t}">{geometry}</mxCell>')
    return ('<mxfile><diagram name="Business Flow"><mxGraphModel grid="1" gridSize="10"><root>'
            + "".join(cells) + '</root></mxGraphModel></diagram></mxfile>')


out = sys.argv[1]
for name, spec in FLOWS.items():
    with open(os.path.join(out, name + ".drawio"), "w") as f:
        f.write(build(spec))
