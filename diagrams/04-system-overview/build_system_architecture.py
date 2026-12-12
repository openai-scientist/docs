"""Build System-Architecture-Diagram.drawio as a layer stack.

Transition view: current Workspace runtime and the four-Workspace target from the Report 7
brief. Deployment availability is documented separately in README.md. Keep the layer kit.
"""
from pathlib import Path

from layer_diagram import WIDTH, X0, Diagram

d = Diagram("sys-arch", "System Architecture")
y = d.band("b1", 1, "Users", 40, "grey", [[
    ("Users", "Researcher, Project Manager, Reviewer, Tenant Admin, Platform Operator", "tb-user"),
    ("Web browser", "Opens the app", "tb-world-www")]])
y = d.band("b2", 2, "Edge", y + 50, "teal", [[
    ("Cloudflare", "DNS, HTTPS, proxy", "si-cloudflare")]])
vps_top = y + 25
y = d.band("b3", 3, "Gateway", y + 70, "teal", [[
    ("Host ingress", "Tunnel to loopback ports", "tb-server")]])
b4 = y + 50
y = d.band("b4", 4, "Application", b4, "blue", [[
    ("Web App", "Next.js website", "si-nextdotjs"),
    ("Platform API", "FastAPI: projects, Workspaces, Runs and Links", "si-fastapi")]])
b5 = y + 50
y = d.band("b5", 5, "Workspaces", b5, "violet", [
    [("Data", "Phases 0–8; data handoff", "tb-robot"),
     ("Question & Hypothesis", "Six phases; Research Canvas", "tb-robot"),
     ("Experiment Design", "S1–S9; locked Protocol", "tb-robot"),
     ("Execution", "Runs, Result and reproducibility", "tb-robot")],
    [("Workspace agent", "OpenAI Agents SDK via 9Router", "tb-brain"),
     ("Skill Registry", "Versions pinned per Workspace", "tb-books"),
     ("Sandbox kernel", "Runs approved code in isolation", "si-python"),
     ("Study Record", "Objects, versions and hashes", "tb-database-import")]])
b6 = y + 50
y = d.band("b6", 6, "Data", b6, "green", [[
    ("Platform Database", "PostgreSQL 16", "si-postgresql"),
    ("File storage", "Cloudflare R2 or local volume", "si-cloudflare")]])
runtime_height = y + 25 - vps_top
d.frame("g_vps", "OpenAI-Scientist runtime and storage", 40, vps_top, 1500, runtime_height,
        "#232F3E")
b7 = y + 70
y = d.band("b7", 7, "Integrations", b7, "amber", [
    [("Google Identity", "Google sign-in", "si-google"),
     ("Resend", "Sign-in codes by email", "si-resend"),
     ("External data sources", "Project databases", "tb-database-import")],
    [("Google Drive", "Provides data files", "si-googledrive"),
     ("9Router", "Routes agent model calls", "si-openai"),
     ("Literature APIs", "OpenAlex, arXiv", "tb-books")]])
b8 = y + 50
end = d.band("b8", 8, "Delivery", b8, "grey", [[
    ("GitHub Actions", "Tests and builds", "si-githubactions"),
    ("Docker Hub", "Stores images", "si-docker"),
    ("Dokploy", "Deploys to the VPS", "di-dokploy")]])

d.edge("e1", "b1", "b2", "Opens via HTTPS")
d.edge("e2", "b2", "b3", "Forwards via HTTPS", label_at=-0.45)
d.edge("e3", "b3", "b4", "Routes requests")
d.edge("e4", "b4", "b5", "Operates Workspaces")
d.edge("e5", "b5", "b7", "Routes prompts, searches",
       "exitX=0;exitY=0.5;entryX=0;entryY=0.5;", [(18, b5 + 120), (18, b7 + 120)], label_at=0.75)
# The Platform API reaches the data layer and the external services past the AI layer, on the
# right of the bands, so no line crosses a card.
right = X0 + WIDTH
d.edge("e6", "b4_0_1", "b6", "Stores objects and files",
       "exitX=1;exitY=0.3333333333333333;entryX=1;entryY=0.5;", [(right + 70, b4 + 50), (right + 70, b6 + 65)])
d.edge("e7", "b4_0_1", "b7", "Signs in, mails, imports",
       "exitX=1;exitY=0.7;entryX=1;entryY=0.5;", [(right + 150, b4 + 83), (right + 150, b7 + 120)])
d.edge("e8", "b8", "g_vps", "Rolls out",
       "exitX=1;exitY=0.5;entryX=1;entryY=0.1;dashed=1;", [(right + 230, b8 + 65),
                                                          (right + 230, vps_top + 0.1 * runtime_height)],
       label_at=-0.6)

d.write(Path(__file__).with_name("System-Architecture-Diagram.drawio"), 1820, end + 40)
