"""Build Harness-Core-Architecture.drawio from the current Workspace agent implementation.

Verified against logos dev e34a2687 on 2026-12-12. Sources: packages/agent/src/logos_agent
(runtime, config, skills, questions, sandbox); services/management/src/management/workspace
(models, kinds, runs, turns, router, skill_context, ask, objects, record, data/tools,
question/agent, design/toolkit, data/sandbox, data/code, design/run), and management/skills.
The Workspace code uses the SDK Docker sandbox, not the standalone logos_exec kernel host.
"""
import sys
from pathlib import Path

from layer_diagram import WIDTH, Diagram

d = Diagram("harness-core", "Harness Core")
y = d.band("b1", 1, "Workspaces", 40, "grey", [[
    ("Project Workspaces", "Data, Question & Hypothesis, Design, Execution", "tb-robot"),
    ("Workspace Run", "Inputs, outputs and metrics", "tb-brain")]])
core_top = y + 25
y = d.band("b2", 2, "Agent setup", y + 70, "violet", [[
    ("Workspace agent", "Pinned Skills, scoped inputs and tools by kind",
     "si-python")]])
y = d.band("b3", 3, "Runtime", y + 50, "blue", [[
    ("OpenAI Agents SDK", "Agent turns and tool calls", "tb-robot"),
    ("Models via 9Router", "Chat Completions or Responses", "tb-messages"),
    ("Agent sessions", "Saved interruptions and resume", "tb-user-shield")]])
y = d.band("b4", 4, "Control", y + 50, "amber", [[
    ("Tool guards", "Phase, evidence and disclosure", "tb-shield-lock"),
    ("Tool approvals", "Researcher, waiting_approval", "tb-user-shield"),
    ("Questions", "Researcher choices and answers", "tb-user-check")]])
y = d.band("b5", 5, "Tools", y + 50, "green", [[
    ("Workspace tools", "Data, Question & Hypothesis, Design", "tb-database-import"),
    ("Skill tools", "Read pinned Registry versions", "tb-shield-lock"),
    ("Sandbox execution", "SDK Docker sandbox, network off", "tb-database-import")]])
d.frame("g_core", "Workspace agent runtime", 40, core_top, WIDTH + 40, y + 25 - core_top, "#7C3AED")
end = d.band("b6", 6, "State", y + 70, "grey", [[
    ("Study Record", "Append-only events and audit hashes", "tb-server"),
    ("Versioned objects", "Pinned inputs and provenance", "tb-server")]])

d.edge("e1", "b1", "b2", "Start a turn", label_at=-0.7)
d.edge("e2", "b2", "b3", "Load context")
d.edge("e3", "b3", "b4", "Check calls")
d.edge("e4", "b4", "b5", "Run tools")
d.edge("e5", "b5", "b6", "Record events", label_at=0.45)

d.write(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("Harness-Core-Architecture.drawio"), WIDTH + 120, end + 40)
