"""Build System-Architecture-Diagram.drawio as a layer stack.

Content is the same as the earlier v2 diagram (deploy files and code of the product repo):
the same components, external services and connections, grouped by layer.
"""
from pathlib import Path

from layer_diagram import WIDTH, X0, Diagram

d = Diagram("sys-arch", "System Architecture")
y = d.band("b1", 1, "Users", 40, "grey", [[
    ("Users", "Researcher, Project Manager, Reviewer, Platform Admin", "tb-user"),
    ("Web browser", "Opens the app", "tb-world-www")]])
y = d.band("b2", 2, "Edge", y + 50, "teal", [[
    ("Cloudflare", "DNS, HTTPS, proxy", "si-cloudflare")]])
vps_top = y + 25
y = d.band("b3", 3, "Gateway", y + 70, "teal", [[
    ("Traefik", "Routes requests", "si-traefikproxy")]])
b4 = y + 50
y = d.band("b4", 4, "Application", b4, "blue", [[
    ("Web App", "Next.js website", "si-nextdotjs"),
    ("Platform API", "FastAPI: projects, runs, budgets, notifications", "si-fastapi")]])
b5 = y + 50
y = d.band("b5", 5, "AI research", b5, "violet", [
    [("AI PI Service", "Advises at stage end, on failure and at close", "tb-brain")],
    [("1. Dataset", "Prepares the data", "tb-robot"),
     ("2. Hypothesis", "Proposes hypotheses", "tb-robot"),
     ("3. Experiment Design", "Plans the analysis", "tb-robot"),
     ("4. Execution", "Runs the analysis", "tb-robot"),
     ("5. Writing", "Drafts the manuscript (optional)", "tb-robot")]])
b6 = y + 50
y = d.band("b6", 6, "Data", b6, "green", [[
    ("Platform Database", "PostgreSQL 16", "si-postgresql"),
    ("Cloudflare R2", "Datasets and files", "si-cloudflare")]])
d.frame("g_vps", "OpenAI-Scientist on a Linux VPS", 40, vps_top, 1500, y + 25 - vps_top,
        "#232F3E")
b7 = y + 70
y = d.band("b7", 7, "External services", b7, "amber", [
    [("Google Identity", "Google sign-in", "si-google"),
     ("Resend", "Sign-in codes by email", "si-resend"),
     ("External data sources", "Project databases", "tb-database-import")],
    [("Google Drive", "Provides data files", "si-googledrive"),
     ("LLM providers", "OpenAI, Gemini, OpenRouter", "si-openai"),
     ("Literature APIs", "OpenAlex, arXiv", "tb-books")]])
b8 = y + 50
end = d.band("b8", 8, "Delivery", b8, "grey", [[
    ("GitHub Actions", "Tests and builds", "si-githubactions"),
    ("Docker Hub", "Stores images", "si-docker"),
    ("Dokploy", "Deploys to the VPS", "di-dokploy")]])

d.edge("e1", "b1", "b2", "HTTPS")
d.edge("e2", "b2", "b3", "HTTPS", label_at=-0.45)
d.edge("e3", "b3", "b4", "Routes requests")
d.edge("e4", "b4", "b5", "HTTP")
d.edge("e5", "b5", "b7", "Prompts, search",
       "exitX=0;exitY=0.5;entryX=0;entryY=0.5;", [(18, b5 + 120), (18, b7 + 110)], label_at=0.75)
# The Platform API reaches the data layer and the external services past the AI layer, on the
# right of the bands, so no line crosses a card.
right = X0 + WIDTH
d.edge("e6", "b4_0_1", "b6", "SQL, S3 API",
       "exitX=1;exitY=0.35;entryX=1;entryY=0.5;", [(right + 70, b4 + 51), (right + 70, b6 + 65)])
d.edge("e7", "b4_0_1", "b7", "OAuth, email, tables, files",
       "exitX=1;exitY=0.7;entryX=1;entryY=0.5;", [(right + 150, b4 + 83), (right + 150, b7 + 120)])
d.edge("e8", "b8", "g_vps", "Rolls out",
       "exitX=1;exitY=0.5;entryX=1;entryY=0.1;dashed=1;", [(right + 230, b8 + 65),
                                                          (right + 230, vps_top + 0.1 * (b7 - 25 - vps_top))],
       label_at=-0.6)

d.write(Path(__file__).with_name("System-Architecture-Diagram.drawio"), 1820, end + 40)
