"""Validate the three Workspace pages and, optionally, their product-code snapshots.

This checks XML geometry and declared source members. It does not claim a draw.io
render review, database execution or the correctness of the five retained legacy tabs.
"""
import argparse
import ast
from itertools import combinations
from pathlib import Path
import xml.etree.ElementTree as E

from build_class_diagrams import BODY, DRAWIO, HEAD, wrap
from workspace_class_model import WORKSPACE_PAGES


def source_members(product):
    count = 0
    for page in WORKSPACE_PAGES:
        for c in page['classes']:
            tree = ast.parse((product / c['source']).read_text())
            cls = next(n for n in tree.body if isinstance(n, ast.ClassDef)
                       and n.name == c['source_class'])
            fields = {n.target.id: n for n in cls.body if isinstance(n, ast.AnnAssign)
                      and isinstance(n.target, ast.Name)}
            methods = {n.name: n for n in cls.body
                       if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}
            attrs, ops = [], []
            for name in c['attr_names']:
                typ = ast.unparse(fields[name].annotation)
                if typ.startswith('Mapped['):
                    typ = typ[7:-1]
                attrs.append(f'+ {name} : {typ}')
            for name in c['op_names']:
                n = methods[name]
                args = [f'{a.arg} : {ast.unparse(a.annotation) if a.annotation else "Any"}'
                        for a in [*n.args.posonlyargs, *n.args.args, *n.args.kwonlyargs]
                        if a.arg not in ('self', 'cls')]
                ops.append(f'+ {name}(' + ', '.join(args) + ') : ' +
                           (ast.unparse(n.returns) if n.returns else 'Any'))
            assert attrs == c['attrs'], (c['name'], 'attribute drift', attrs)
            assert ops == c['ops'], (c['name'], 'operation drift', ops)
            if c['name'] != c['source_class']:
                # SkillRow is an actual import alias, not an invented classifier.
                service = ast.parse((product / 'services/management/src/management/skills/service.py').read_text())
                assert any(isinstance(n, ast.ImportFrom) and
                           n.module == 'management.skills.models' and
                           any(a.name == c['source_class'] and a.asname == c['name'] for a in n.names)
                           for n in service.body), c['name']
            count += 1
    print(f'Source: {count} class snapshots; selected fields and operation signatures match')


def overlap(a, b, c, d):
    return min(max(a, b), max(c, d)) - max(min(a, b), min(c, d)) > 1


def geometry():
    document = E.parse(DRAWIO).getroot()
    assert len(document.findall('diagram')) == 8
    for page in WORKSPACE_PAGES:
        d = next(d for d in document if d.get('id') == page['id'])
        assert d.get('name') == page['name']
        cells = d.findall('.//mxCell')
        boxes = {}
        for c in cells:
            if 'swimlane;' in c.get('style', ''):
                g = c.find('mxGeometry')
                boxes[c.get('id')] = tuple(float(g.get(k, '0')) for k in ('x', 'y', 'width', 'height'))
        assert set(boxes) == {c['name'] for c in page['classes']}
        for name, (x, y, w, h) in boxes.items():
            assert all(v % 10 == 0 for v in (x, y, w, h)), (name, 'off grid')
            c = next(c for c in page['classes'] if c['name'] == name)
            assert HEAD.getlength(name) + 30 <= w, (name, 'header width')
            assert all(BODY.getlength(s) + 20 <= w for s in wrap(c['attrs']) + wrap(c['ops'])), (name, 'member width')
        for (n, (x, y, w, h)), (m, (u, v, a, b)) in combinations(boxes.items(), 2):
            assert not (overlap(x, x+w, u, u+a) and overlap(y, y+h, v, v+b)), (n, m, 'box overlap')
        paths = []
        for c in cells:
            if c.get('edge') != '1':
                continue
            styles = dict(v.split('=', 1) for v in c.get('style', '').split(';') if '=' in v)
            assert styles['edgeStyle'] == 'orthogonalEdgeStyle'
            s, t = c.get('source'), c.get('target')
            sg, tg = boxes[s], boxes[t]
            start = (sg[0]+sg[2]*float(styles['exitX']), sg[1]+sg[3]*float(styles['exitY']))
            end = (tg[0]+tg[2]*float(styles['entryX']), tg[1]+tg[3]*float(styles['entryY']))
            points = [start] + [(float(p.get('x')), float(p.get('y')))
                                for p in c.findall('./mxGeometry/Array/mxPoint')] + [end]
            for a, b in zip(points, points[1:]):
                # XML rounds fractions to 4 places and waypoints to 1 decimal.
                vertical, horizontal = abs(a[0]-b[0]) < .15, abs(a[1]-b[1]) < .15
                assert vertical or horizontal, (s, t, 'diagonal')
                for n, (x, y, w, h) in boxes.items():
                    if n in (s, t):
                        continue
                    assert not (vertical and x < a[0] < x+w and overlap(a[1], b[1], y, y+h)), (s, t, n, 'transit')
                    assert not (horizontal and y < a[1] < y+h and overlap(a[0], b[0], x, x+w)), (s, t, n, 'transit')
            paths.append((s, t, points))
        assert len(paths) == len(page['relations'])
        for (s, t, p), (u, v, q) in combinations(paths, 2):
            for a, b in zip(p, p[1:]):
                for c, e in zip(q, q[1:]):
                    assert not (abs(a[0]-b[0]) < .15 and abs(c[0]-e[0]) < .15 and
                                abs(a[0]-c[0]) < .15 and overlap(a[1], b[1], c[1], e[1])), (s, t, u, v, 'shared vertical')
                    assert not (abs(a[1]-b[1]) < .15 and abs(c[1]-e[1]) < .15 and
                                abs(a[1]-c[1]) < .15 and overlap(a[0], b[0], c[0], e[0])), (s, t, u, v, 'shared horizontal')
        print(f'{page["name"]}: {len(boxes)} classes, {len(paths)} direct relations; geometry passed')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-root', type=Path)
    args = parser.parse_args()
    geometry()
    if args.source_root:
        source_members(args.source_root)
