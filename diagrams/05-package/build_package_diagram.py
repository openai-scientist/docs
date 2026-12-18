"""One UML package diagram per codebase, generated from the product source folders.

usage: build_package_diagram.py [--frontend] out.drawio

Sources:
- web app: ai-research-platform-fe/src (Next.js)
- Platform: logos/services/management/src/management; the layers follow the import-linter
  contract "Feature layering" in services/management/pyproject.toml
- engines, data job runner and shared libraries: logos/services/oversight, logos/stages/*,
  logos/services/runner, logos/packages/*; package dependencies from each pyproject.toml
Dependencies point from the user to the used package. Inside a layered frame only adjacent
layers are drawn; a higher layer may use any lower one.
"""
import argparse
from pathlib import Path
from html import escape

cells = []
# black and white like the SEP490 sample and diagrams/README.md: names only, descriptions go in the table
PKG = ('shape=folder;tabWidth={tw};tabHeight=22;tabPosition=left;html=1;whiteSpace=wrap;verticalAlign={va};'
       'align=center;spacingTop={st};fontFamily=Arial;fontSize=12;fontStyle=1;fillColor=#ffffff;strokeColor=#000000;')


def pkg(id_, name, x, y, w, h, note='', frame=False, fill=None, stroke=None):
    # UML: a package drawn with its members carries its name in the tab, otherwise in the body
    style = PKG.format(tw=80, va='middle', st=18)
    if frame:
        style = PKG.format(tw=min(w - 20, 8 * len(name) + 20), va='top', st=2).replace('align=center', 'align=left;spacingLeft=6')
    cells.append(f'<mxCell id="{id_}" value="{escape(name)}" style="{style}" vertex="1" parent="1">'
                 f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')


def dep(a, b, label='', exit_=None, entry=None, via=None):
    pts = ''
    if exit_:
        pts += f'exitX={exit_[0]};exitY={exit_[1]};exitDx=0;exitDy=0;'
    if entry:
        pts += f'entryX={entry[0]};entryY={entry[1]};entryDx=0;entryDy=0;'
    cells.append(f'<mxCell id="d_{a}_{b}" value="{escape(label)}" style="edgeStyle=orthogonalEdgeStyle;rounded=0;'
                 f'html=1;dashed=1;endArrow=open;endFill=0;strokeColor=#000000;fontFamily=Arial;fontSize=11;labelBackgroundColor=#ffffff;{pts}" '
                 f'edge="1" parent="1" source="{a}" target="{b}"><mxGeometry relative="1" as="geometry">'
                 + (('<Array as="points">' + ''.join(f'<mxPoint x="{px}" y="{py}"/>' for px, py in via) + '</Array>') if via else '')
                 + '</mxGeometry></mxCell>')


BW, BH = 200, 70  # package box

def build_backend():
    # --- services: the three deployable services of logos/services
    pkg('sv', 'services', 40, 610, 1250, 1560, frame=True)

    # management (FastAPI), layered by the import-linter contract "Feature layering"
    pkg('mg', 'management', 60, 660, 900, 1480, frame=True)
    layers = [
        [('mg_monitoring', 'monitoring'), ('mg_workspace', 'workspace'), ('mg_research', 'research')],
        [('mg_skills', 'skills')],
        [('mg_datasets', 'datasets'), ('mg_runners', 'runners')],
        [('mg_connections', 'connections')],
        [('mg_projects', 'projects')],
        [('mg_authority', 'authority')],
        [('mg_identity', 'identity'), ('mg_notifications', 'notifications')],
        [('mg_audit', 'audit')],
        [('mg_access', 'access')],
        [('mg_configuration', 'configuration')],
    ]
    y = 740
    prev = []
    for layer in layers:
        xs = {1: [410], 2: [250, 570], 3: [170, 410, 650]}[len(layer)]
        for (id_, n), x in zip(layer, xs):
            pkg(id_, n, x, y, BW, BH)
        ids = [l[0] for l in layer]
        for a in prev:
            for b in ids:
                if len(prev) == 2 and len(ids) == 2 and prev.index(a) != ids.index(b):
                    continue  # parallel pairs: draw straight down only
                # Separate ports on a fan-in/fan-out avoid stacked strokes.
                if len(ids) == 1 and len(prev) > 1:
                    k = prev.index(a)
                    port = (k + 1) / (len(prev) + 1)
                    dep(a, b, exit_=(0.5, 1), entry=(port, 0),
                        via=[(xs[0] + BW * port, y - 30 + k * 10)])
                elif len(prev) == 1 and len(ids) > 1:
                    k = ids.index(b)
                    port = (k + 1) / (len(ids) + 1)
                    dep(a, b, exit_=(port, 1), entry=(0.5, 0),
                        via=[(410 + BW * port, y - 30 + k * 10)])
                else:
                    dep(a, b)
        prev = ids
        y += 120
    # core : db : infra are independent siblings of the lowest layer (no package of their own)
    for id_, n, x in [('mg_db', 'db', 170), ('mg_core', 'core', 410), ('mg_infra', 'infra', 650)]:
        pkg(id_, n, x, y + 20, BW, BH)
    for k, target in enumerate(['mg_db', 'mg_core', 'mg_infra']):
        dep('mg_configuration', target, exit_=((k + 1) / 4, 1), entry=(0.5, 0),
            via=[(460 + k * 50, y - 30 + k * 10)])

    pkg('sv_oversight', 'oversight', 1025, 740, 210, BH)
    pkg('sv_runner', 'runner', 1025, 1010, 210, BH)

    # --- stages: the five stage engines (separate HTTP services)
    pkg('st', 'stages', 1330, 610, 460, 400, frame=True)
    for i, (id_, n) in enumerate([('st_dataset', 'dataset'), ('st_hypothesis', 'hypothesis'),
                                  ('st_design', 'experiment_design'), ('st_execution', 'execution'),
                                  ('st_writing', 'writing')]):
        x = 1455 if i == 4 else 1345 + (i % 2) * 225
        pkg(id_, n, x, 670 + (i // 2) * 110, 210, BH)

    # --- packages: shared libraries; logos_recompute has no package dependency
    pkg('sh', 'packages', 1330, 1060, 460, 870, frame=True)
    for id_, n, x, y_ in [('sh_discovery', 'discovery', 1345, 1120), ('sh_recompute', 'recompute', 1490, 1120),
                          ('sh_analysis', 'analysis', 1635, 1120), ('sh_engine', 'engine', 1345, 1250),
                          ('sh_connectors', 'connectors', 1490, 1250),
                          ('sh_tables', 'tables', 1635, 1250), ('sh_contract', 'contract', 1490, 1400)]:
        pkg(id_, n, x, y_, 140, BH)
    dep('sh_discovery', 'sh_engine')
    dep('sh_discovery', 'sh_connectors', exit_=(0.75, 1), entry=(0.15, 0),
        via=[(1450, 1220), (1511, 1220)])
    dep('sh_analysis', 'sh_tables')
    dep('sh_engine', 'sh_contract', exit_=(0.5, 1), entry=(0.2, 0))
    dep('sh_tables', 'sh_contract', exit_=(0.5, 1), entry=(0.8, 0))
    dep('sh_connectors', 'sh_contract', exit_=(0.5, 1), entry=(0.5, 0))

    # Workspace cores and runtime packages, all present in packages/*/pyproject.toml.
    # exec is the sandbox/kernel library; its name does not imply a finished Execution Workspace.
    for id_, name, x, y_ in [
        ('sh_data', 'data', 1345, 1550), ('sh_question', 'question', 1570, 1550),
        ('sh_design', 'design', 1345, 1680), ('sh_exec', 'exec', 1570, 1680),
        ('sh_agent', 'agent', 1570, 1810),
    ]:
        pkg(id_, name, x, y_, BW, BH)
    dep('sh_question', 'sh_data', exit_=(0, 0.5), entry=(1, 0.5))
    dep('sh_exec', 'sh_agent', exit_=(0.5, 1), entry=(0.5, 0))
    dep('sh_engine', 'sh_agent', exit_=(0, 0.5), entry=(0, 0.5),
        via=[(1335, 1285), (1335, 1845)])
    dep('sh_tables', 'sh_data', exit_=(0.85, 1), entry=(0.5, 0),
        via=[(1754, 1510), (1445, 1510)])

    # --- cross-package dependencies (Python imports are plain usage, not UML «import»)
    pkg('external_fe', 'ai-research-platform-fe', 480, 470, 240, BH)
    dep('external_fe', 'mg', '«use» HTTP', exit_=(0.5, 1), entry=(0.6, 0))
    dep('mg_research', 'sv_oversight', '«use» HTTP', exit_=(1, 0.5), entry=(0, 0.5))
    dep('mg_research', 'st', '«use» HTTP', exit_=(0.8, 0), entry=(0, 0.075), via=[(810, 640)])
    dep('mg_runners', 'sv_runner', '«use» HTTP', exit_=(1, 0.5), entry=(0, 0.5))
    dep('mg', 'sh', '«use»', exit_=(1, 0.9), entry=(0, 0.9),
        via=[(1240, 1992), (1240, 1843)])
    dep('sv_oversight', 'sh', '«use»', exit_=(1, 0.5), entry=(0, 0.1), via=[(1310, 775), (1310, 1147)])
    dep('sv_runner', 'sh', '«use»', exit_=(1, 0.5), entry=(0, 0.3), via=[(1290, 1045), (1290, 1321)])
    dep('st', 'sh', '«use»', exit_=(0.5, 1), entry=(0.5, 0))

    # UML frame "pkg <name>" around the whole diagram
    cells.insert(0, '<mxCell id="frame" value="pkg BeyondAI-Scientist" style="shape=umlFrame;whiteSpace=wrap;html=1;'
                 'width=170;height=28;fontFamily=Arial;fontSize=12;fontStyle=1;strokeColor=#000000;fillColor=none;" '
                 'vertex="1" parent="1"><mxGeometry x="10" y="420" width="1810" height="1780" as="geometry"/></mxCell>')


def build_frontend():
    # Namespace containment uses actual folders; route-local helpers stay in their route.
    pkg('src', 'src', 40, 80, 1750, 1450, frame=True)
    pkg('app', 'app', 60, 130, 1710, 600, frame=True)
    pkg('app_main', '(main)', 80, 180, 870, 500, frame=True)
    main_routes = ['(sign-in)', '_components', 'admin', 'chat', 'dashboard',
                   'mail', 'projects', 'reviews', 'unauthorized']
    for i, name in enumerate(main_routes):
        pkg(f'main_{i}', name, 110 + (i % 3) * 280, 250 + (i // 3) * 140, 240, BH)
    pkg('app_external', '(external)', 980, 180, 480, 380, frame=True)
    for i, name in enumerate(['_components', '_hooks', 'about', 'contact', 'privacy', 'terms']):
        pkg(f'external_{i}', name, 1010 + (i % 2) * 230, 250 + (i // 2) * 100, 200, BH)
    pkg('app_api', 'api', 1490, 180, 260, 190, frame=True)
    pkg('api_google', 'google-connections', 1510, 250, 220, BH)
    pkg('app_llms', 'llms.txt', 1510, 450, 220, BH)

    # A selected import graph, not an inferred layering contract. Evidence is in README.md.
    for i, name in enumerate(['components', 'hooks', 'server', 'stores']):
        x = 140 + i * 400
        pkg(name, name, x, 900, BW, BH)
        dep('app', name, '«use»', exit_=((x + BW / 2 - 60) / 1710, 1), entry=(0.5, 0))
    pkg('lib', 'lib', 740, 1130, BW, BH)
    for i, name in enumerate(['components', 'hooks', 'server', 'stores']):
        lane = 1030 + i * 20
        port = (i + 1) / 5
        dep(name, 'lib', '«use»', exit_=(0.5, 1), entry=(port, 0),
            via=[(240 + i * 400, lane), (740 + BW * port, lane)])
    pkg('types', 'types', 1190, 1130, BW, BH)
    dep('lib', 'types', '«use»', exit_=(1, 0.5), entry=(0, 0.5))

    # Other real src folders are shown without inventing dependencies for them.
    for i, name in enumerate(['config', 'data', 'navigation', 'scripts', 'styles', 'utils']):
        pkg(name, name, 110 + i * 280, 1350, 220, BH)
    dep('scripts', 'lib', '«use»', exit_=(0.5, 0), entry=(0.5, 1),
        via=[(1060, 1260), (840, 1260)])

    # lib/api uses the app-origin HTTP rewrite to logos. No backend internals are expanded.
    pkg('external_logos', 'logos', 740, 1630, BW, BH)
    dep('lib', 'external_logos', '«use» HTTP', exit_=(0, 0.5), entry=(0.5, 0),
        via=[(70, 1165), (70, 1580), (840, 1580)])
    cells.insert(0, '<mxCell id="frame" value="pkg ai-research-platform-fe" '
                 'style="shape=umlFrame;whiteSpace=wrap;html=1;width=230;height=28;'
                 'fontFamily=Arial;fontSize=12;fontStyle=1;strokeColor=#000000;fillColor=none;" '
                 'vertex="1" parent="1"><mxGeometry x="10" y="20" width="1810" height="1740" as="geometry"/></mxCell>')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--frontend', action='store_true', help='draw ai-research-platform-fe instead of logos')
    parser.add_argument('out', type=Path, help='destination .drawio file')
    args = parser.parse_args()
    cells.clear()
    if args.frontend:
        build_frontend()
    else:
        build_backend()
    page = 'Package Diagram Frontend' if args.frontend else 'Package Diagram'
    xml = (f'<mxfile><diagram name="{page}"><mxGraphModel grid="1" gridSize="10"><root><mxCell id="0"/>'
           '<mxCell id="1" parent="0"/>' + ''.join(cells) + '</root></mxGraphModel></diagram></mxfile>')
    args.out.write_text(xml, encoding='utf-8')


if __name__ == '__main__':
    main()
