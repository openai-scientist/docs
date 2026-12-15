"""Build Workspace-Architecture.drawio: the core block of the System Architecture, opened up.
The four Workspaces, the one agent each runs, its tools and stored state, drawn with the same
UML 2 layer kit as the System Architecture figure."""
from pathlib import Path

from uml_layers import X0, W, FRAME, bend, cells, comp, edge, package, write

G = 40
y = 40; t1 = y
y = package("p1", "Platform", y, 1)
comp("api", "Platform API", "FastAPI", "si-fastapi", 0, t1)
y += G; core_top = y - 18; t2 = y
y = package("p2", "Workspaces", y, 1)
for i, (n, steps) in enumerate([("Data", "nine phases"), ("Question & Hypothesis", "seven phases"),
                                ("Experiment Design", "nine steps, lock"), ("Execution", "five steps")]):
    comp(f"w{i}", n, steps, "tb-robot", i, t2)
y += G; t3 = y
y = package("p3", "Agent runtime", y, 1)
comp("agent", "Workspace Agent", "OpenAI Agents SDK", "tb-brain", 0, t3)
comp("roles", "Agent Roles", "Assistant, Methodologist, Skeptic, Critic", "tb-user", 1, t3)
comp("guard", "Tool Guards", "phase, evidence, approval", "tb-shield-lock", 2, t3)
comp("sess", "Agent Sessions", "interrupt and resume", "tb-messages", 3, t3)
y += G; t4 = y
y = package("p4", "Tools and state", y, 1)
comp("skill", "Skill Registry", "pinned versions", "tb-books", 0, t4)
comp("box", "Sandbox Kernel", "Docker, network off", "si-docker", 1, t4)
comp("rec", "Study Record", "append-only, hashes", "tb-database-import", 2, t4)
comp("db", "Platform Database", "PostgreSQL 16", "si-postgresql", 3, t4)
core_bot = y + 18
y += G + 20; t5 = y
y = package("p5", "External services", y, 1)
comp("llm", "Model Provider", "Chat Completions", "si-openai", 0, t5)
comp("lit", "Literature APIs", "OpenAlex, arXiv", "tb-books", 1, t5)
cells.append(("core", "&lt;b&gt;«subsystem» Workspace core&lt;/b&gt;", FRAME,
              (X0 - 20, core_top, W + 40, core_bot - core_top)))

edge("e1", "api", "p2", "start turn, sync", "entryX=0.11;entryY=0;")
edge("e2", "p2", "p3", "in-process", "exitX=0.11;exitY=1;entryX=0.11;entryY=0;")
edge("e3", "p3", "p4", "tool calls, sync", "exitX=0.11;exitY=1;entryX=0.11;entryY=0;")
edge("e4", "p4", "api", "events, async", "exitX=0;exitY=0.5;entryX=0;entryY=0.5;dashed=1;")
R = X0 + W
edge("e5", "p3", "p5", "HTTPS, sync", "exitX=1;exitY=0.5;entryX=1;entryY=0.5;")
bend("e4", X0 - 50, "p4", .5, "api", .5)
bend("e5", R + 60, "p3", .5, "p5", .5)
write(Path(__file__).with_name("Workspace-Architecture.drawio"), "ws-arch", "Workspace Architecture", y + 40)
