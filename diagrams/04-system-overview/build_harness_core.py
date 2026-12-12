"""Build Harness-Core-Architecture.drawio: the harness core and the hosts that run it.

Source: logos/packages/engine/src/logos_engine/harness (spec, contract, loop, actions, arguments,
permissions, questions, review, journal, host); callers: stages/{dataset,hypothesis,
experiment-design} and services/oversight.
"""
import sys
from pathlib import Path

from layer_diagram import WIDTH, Diagram

d = Diagram("harness-core", "Harness Core")
y = d.band("b1", 1, "Callers", 40, "grey", [[
    ("Stage engines", "Dataset, Hypothesis, Experiment Design", "tb-robot"),
    ("AI PI Service", "Advises on a run", "tb-brain")]])
core_top = y + 25
y = d.band("b2", 2, "Declaration", y + 70, "violet", [[
    ("Stage declaration", "Contract items, tools, guards, reviewers and the hand-off",
     "si-python")]])
y = d.band("b3", 3, "Control", y + 50, "blue", [[
    ("Agent loop", "One bounded task per red item", "tb-robot"),
    ("Questions", "To the researcher, one at a time", "tb-messages"),
    ("Review loop", "Reviewers judge, a fixer repairs", "tb-user-shield")]])
y = d.band("b4", 4, "Safety", y + 50, "amber", [[
    ("Argument check", "Refuses values not in the workspace", "tb-shield-lock"),
    ("Guards", "Stage rules before an action", "tb-user-shield"),
    ("Permission level", "Auto, do then review, must ask", "tb-user-check")]])
y = d.band("b5", 5, "State", y + 50, "green", [[
    ("Workspace", "Versioned objects", "tb-database-import"),
    ("Contract items", "Each red, green or needs you", "tb-shield-lock"),
    ("Journal", "Decisions and inbox; resumes after a crash", "tb-database-import")]])
d.frame("g_core", "Harness core", 40, core_top, WIDTH + 40, y + 25 - core_top, "#7C3AED")
end = d.band("b6", 6, "Host", y + 70, "grey", [[
    ("Stage run context", "Saves outputs, sends events, asks", "tb-server"),
    ("AI PI host", "The same six members for a consultation", "tb-server")]])

d.edge("e1", "b1", "b2", "Run the core", label_at=-0.7)
d.edge("e2", "b2", "b3", "Sets the work")
d.edge("e3", "b3", "b4", "Every tool call")
d.edge("e4", "b4", "b5", "Writes and logs")
d.edge("e5", "b5", "b6", "Saved through", label_at=0.45)

d.write(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("Harness-Core-Architecture.drawio"), WIDTH + 120, end + 40)
