"""Build the Report 2 iteration and milestone Gantt chart as an editable draw.io file.

Weeks start on Monday 07/09/2026 (Week 1); It1–It7 are two-week sprints and It8 is the final week.
"""
import sys
from xml.sax.saxutils import escape

WEEKS, LABEL_W, WEEK_W, ROW_H, TOP = 15, 300, 46, 34, 40
rows = [  # label, start week, length in weeks
    ("It1  Requirements and System Design", 1, 2),
    ("It2  Design Documentation, Platform Foundation", 3, 2),
    ("It3  Account, Project and Workspace Pages", 5, 2),
    ("It4  Research Data Management", 7, 2),
    ("It5  AI Workflow, Dataset and Hypothesis", 9, 2),
    ("It6  Experiment, Execution and Evidence", 11, 2),
    ("It7  Review, Manuscript and Dossier", 13, 2),
    ("It8  Testing, Deployment and Handover", 15, 1),
]
milestones = [  # label, week (milestone drawn at the end of that week unless start)
    ("Review 1", 4.5), ("Baseline", 6), ("Review 2", 8.5), ("Council 1.1", 14), ("Council 1.2", 15),
]
base = "html=1;fontFamily=Calibri;fontSize=12;strokeColor=#333333;"
cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
n = 0


def box(label, x, y, w, h, style):
    global n
    n += 1
    cells.append(f'<mxCell id="c{n}" value="{escape(label)}" style="{base}{style}" vertex="1" parent="1">'
                 f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')


box("Iteration", 0, TOP, LABEL_W, ROW_H, "fillColor=#FFE8E1;fontStyle=1;align=left;spacingLeft=6")
for w in range(1, WEEKS + 1):
    box(f"W{w}", LABEL_W + (w - 1) * WEEK_W, TOP, WEEK_W, ROW_H, "fillColor=#FFE8E1;fontStyle=1")
for r, (label, start, length) in enumerate(rows):
    y = TOP + (r + 1) * ROW_H
    box(label, 0, y, LABEL_W, ROW_H, "fillColor=#FFFFFF;align=left;spacingLeft=6")
    for w in range(WEEKS):
        box("", LABEL_W + w * WEEK_W, y, WEEK_W, ROW_H, "fillColor=#FFFFFF;strokeColor=#DDDDDD")
    box("", LABEL_W + (start - 1) * WEEK_W + 3, y + 8, length * WEEK_W - 6, ROW_H - 16,
        "rounded=1;fillColor=#CC0000;strokeColor=#CC0000")
my = TOP + (len(rows) + 1) * ROW_H + 14
for i, (label, week) in enumerate(milestones):
    x = LABEL_W + week * WEEK_W
    box("", x - 8, my, 16, 16, "rhombus;fillColor=#333333")
    box(label, x - 45, my + 18 + (i % 2) * 18, 90, 18, "text;strokeColor=none;fillColor=none")
box("Milestones", 0, my - 2, LABEL_W, 20, "text;strokeColor=none;fillColor=none;align=left;spacingLeft=6;fontStyle=1")
xml = ('<mxfile><diagram name="Iteration Gantt"><mxGraphModel dx="1000" dy="500" grid="1" gridSize="10">'
       '<root>' + "".join(cells) + '</root></mxGraphModel></diagram></mxfile>')
open(sys.argv[1], "w").write(xml)
