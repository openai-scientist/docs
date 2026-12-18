"""Build System-Architecture-Diagram.drawio: layers drawn as UML 2 packages, each part a
«component» with its tech icon, each connector labelled with its protocol."""
from pathlib import Path

from uml_layers import CW, GAP, X0, W, FRAME, bend, cells, col, comp, edge, package, write

G = 40
y = 40; t1 = y
y = package("p1", "Client", y, 1)
comp("browser", "Web browser", "Researcher, PM, Reviewer, Admins", "tb-world-www", 0, t1)
y += G; t2 = y
y = package("p2", "Edge", y, 1)
comp("cf", "Cloudflare", "DNS, TLS, proxy", "si-cloudflare", 0, t2)
y += G; sys_top = y - 18; t3 = y
y = package("p3", "Gateway", y, 1)
comp("ingress", "Host ingress", "tunnel to loopback", "tb-server", 0, t3)
y += G; t4 = y
y = package("p4", "Application", y, 1)
comp("web", "Web App", "Next.js", "si-nextdotjs", 0, t4)
comp("api", "Platform API", "FastAPI", "si-fastapi", 2, t4)
y += G; t5 = y
y = package("p5", "Workspaces", y, 2)
for i, n in enumerate(["Data", "Question &amp; Hypothesis", "Experiment Design", "Execution"]):
    comp(f"w{i}", n.replace("&amp;", "&"), "Workspace", "tb-robot", i, t5)
for i, (n, tch, ic) in enumerate([("Workspace Agent", "OpenAI Agents SDK", "tb-brain"),
                                  ("Skill Registry", "pinned versions", "tb-books"),
                                  ("Sandbox Kernel", "Python", "si-python"),
                                  ("Study Record", "versioned objects", "tb-database-import")]):
    comp(f"k{i}", n, tch, ic, i, t5, 1)
y += G; t6 = y
y = package("p6", "Data", y, 1)
comp("db", "Platform Database", "PostgreSQL 16", "si-postgresql", 0, t6)
comp("fs", "File Store", "Cloudflare R2 / volume", "si-cloudflare", 1, t6)
sys_bot = y + 18
y += G + 20; t7 = y
y = package("p7", "External services", y, 2)
for i, (n, tch, ic) in enumerate([("Google Identity", "OAuth 2.0", "si-google"),
                                  ("Resend", "email", "si-resend"),
                                  ("External Data Sources", "databases", "tb-database-import"),
                                  ("Google Drive", "data files", "si-googledrive")]):
    comp(f"x{i}", n, tch, ic, i, t7)
for i, (n, tch, ic) in enumerate([("Model Provider", "LLM", "si-openai"),
                                  ("Literature APIs", "OpenAlex, arXiv", "tb-books")]):
    comp(f"y{i}", n, tch, ic, i, t7, 1)
y += G; t8 = y
y = package("p8", "Delivery", y, 1)
for i, (n, tch, ic) in enumerate([("GitHub Actions", "CI", "si-githubactions"),
                                  ("Docker Hub", "image registry", "si-docker"),
                                  ("Dokploy", "deployer", "di-dokploy")]):
    comp(f"d{i}", n, tch, ic, i, t8)
cells.append(("sys", "&lt;b&gt;«system» BeyondAI-Scientist&lt;/b&gt;", FRAME, (X0 - 20, sys_top, W + 40, sys_bot - sys_top)))

FX = round((col(2) + CW / 2 - X0) / W, 4)
edge("e1", "browser", "cf", "HTTPS")
edge("e2", "cf", "ingress", "HTTPS tunnel")
edge("e3", "ingress", "web", "HTTP")
edge("e4", "web", "api", "REST sync, SSE async")
edge("e5", "api", "p5", "in-process", f"entryX={FX};entryY=0;")
edge("e6", "p5", "p6", "SQL :5432, S3 API", f"exitX={FX};exitY=1;entryX={FX};entryY=0;")
R = X0 + W
edge("e7", "p5", "p7", "HTTPS APIs",
     "exitX=1;exitY=0.5;entryX=1;entryY=0.3;", [(R + 60, 0), (R + 60, 0)])
edge("e8", "p8", "sys", "deploy", "exitX=0;exitY=0.5;entryX=0;entryY=0.5;dashed=1;", [(X0 - 50, 0), (X0 - 50, 0)])

bend("e7", R + 60, "p5", .5, "p7", .3)
bend("e8", X0 - 50, "p8", .5, "sys", .5)
write(Path(__file__).with_name("System-Architecture-Diagram.drawio"), "sys-arch", "System Architecture", y + 40)
