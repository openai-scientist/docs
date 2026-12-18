"""Validate the editable sequences, deterministic builders and backend call names.

Usage: python3 diagrams/08-sequence/validate_sequence_groups.py [product-repo]
No product code is imported or executed. No images are exported.
"""
import ast
from collections import defaultdict
from html import unescape
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as E

from sequence_flows import GROUPS, START_FINISH
from build_sequence_groups import OUT, REPORT7, draw_page, interaction, tabs, walk

PRODUCT = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT.parents[2] / 'capstone-projects/projects/logos'
# ORM and connector boundary methods, not invented domain functions.
BOUNDARY = {'get', 'add', 'flush', 'execute', 'scalar', 'scalars', 'select',
            'update', 'delete', 'put', 'open', 'post', 'query', 'save'}
EXPECTED = [5, 12, 9, 17, 9, 5, 5, 9]


def definitions():
    found = defaultdict(list)
    for base in ('services/management/src/management', 'packages'):
        for path in (PRODUCT / base).rglob('*.py'):
            if any(part in ('tests', '__pycache__', '.venv') for part in path.parts):
                continue
            for node in ast.walk(ast.parse(path.read_text(encoding='utf-8'))):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    found[node.name].append((path.relative_to(PRODUCT).as_posix(), node.lineno))
    return found


def check_model(page):
    cells = page.findall('.//mxCell')
    by_id = {cell.get('id'): cell for cell in cells}
    assert len(cells) == len(by_id), page.get('name')
    model = page.find('mxGraphModel')
    width, height = float(model.get('pageWidth')), float(model.get('pageHeight'))
    numbers = []
    levels = []

    def bounds(cid):
        cell = by_id[cid]
        g = cell.find('mxGeometry')
        x, y, w, h = (float(g.get(k, 0)) for k in ('x', 'y', 'width', 'height'))
        if cell.get('parent') not in ('0', '1'):
            px, py, _, _ = bounds(cell.get('parent'))
            x, y = x + px, y + py
        return x, y, w, h

    def anchor(cell, key, prefix):
        x, y, w, h = bounds(cell.get(key))
        style = dict(part.split('=', 1) for part in cell.get('style', '').split(';') if '=' in part)
        return x + w * float(style[prefix + 'X']), y + h * float(style[prefix + 'Y'])

    for cell in cells:
        cid, style = cell.get('id'), cell.get('style', '')
        for attr in ('source', 'target'):
            if cell.get(attr):
                assert cell.get(attr) in by_id, (page.get('name'), cid, attr)
        g = cell.find('mxGeometry')
        if cell.get('vertex') == '1':
            x, y, w, h = (float(g.get(k, 0)) for k in ('x', 'y', 'width', 'height'))
            if cell.get('parent') not in ('0', '1'):
                parent = by_id[cell.get('parent')].find('mxGeometry')
                x += float(parent.get('x', 0))
                y += float(parent.get('y', 0))
            assert 0 <= x <= x + w <= width, (page.get('name'), cid, 'horizontal bounds')
            assert 0 <= y <= y + h <= height, (page.get('name'), cid, 'vertical bounds')
            assert 'shape=note' not in style
            if 'participant=umlActor' not in style and 'shape=umlLifeline' in style:
                assert cell.get('value', '').startswith(': '), (page.get('name'), cid)
        if cell.get('edge') == '1' and re.fullmatch(r'm\d+', cid):
            numbers.append(int(cid[1:]))
            assert cell.get('source') != cell.get('target'), (page.get('name'), cid, 'unrouted self-call')
            _, source_y = anchor(cell, 'source', 'exit')
            _, target_y = anchor(cell, 'target', 'entry')
            assert abs(source_y - target_y) < 1e-6, (page.get('name'), cid, 'non-horizontal message')
            levels.append(round(source_y, 6))
            value = unescape(cell.get('value', ''))
            assert value.replace('<br>', ' ').startswith(f'{numbers[-1]}: '), (page.get('name'), cid, value)
            assert 'labelBackgroundColor=#FFFFFF' in style
    assert numbers == list(range(1, len(numbers) + 1)), page.get('name')
    assert levels == sorted(set(levels)), (page.get('name'), 'overlapping or reversed message rows')


def validate():
    defs = definitions()
    assert defs, f'Product source not found: {PRODUCT}'
    assert [len(g['flows']) for g in GROUPS] == EXPECTED
    evidence = defaultdict(set)
    all_flows = [f for g in GROUPS for f in g['flows']] + [START_FINISH]
    for f in all_flows:
        names, tree = interaction(f)
        for msg in walk(tree):
            assert msg['from'] in names and msg['to'] in names, (f['title'], msg)
            if msg.get('reply') or msg['from'] in f.get('actors', ['u']):
                continue
            match = re.fullmatch(r'([a-z_][a-z_0-9]*)\(.*\)', msg['label'])
            assert match, (f['title'], 'call must be snake_case', msg['label'])
            name = match[1]
            assert name in defs or name in BOUNDARY, (f['title'], 'undefined call', name)
            if name in defs:
                evidence[name].update(defs[name])
            if msg['to'] == 'd':
                assert msg['from'] == 'repo' and msg['label'] in ('query(criteria)', 'save(records)')
        if f['state'] == 'target-state':
            assert set(names) == {'u', 'w'}, f['title']
            assert names['w'] == ': BeyondAI-Scientist'
    paths = []
    for group in GROUPS:
        path = OUT / group['folder'] / f"Sequence-Diagrams-{group['slug']}.drawio"
        actual = E.parse(path).getroot()
        expected = tabs(group)
        assert len(actual) == len(expected)
        for (_, flow, generated, _), saved in zip(expected, actual):
            # Indentation is not part of the editable model.
            assert astuple(generated) == astuple(saved), (path, flow['title'], 'stale generated page')
            check_model(saved)
        paths.append(path)
    report_flows = {f['title']: f for f in all_flows}
    report_path = OUT / 'report7/Sequence-Diagrams-Report7.drawio'
    report = E.parse(report_path).getroot()
    generated = tabs(dict(folder='report7', flows=[report_flows[name] for name in REPORT7]))
    assert len(report) == 5
    for (_, _, page, _), saved in zip(generated, report):
        assert astuple(page) == astuple(saved)
        check_model(saved)
    paths.append(report_path)
    standalone = OUT / 'Sequence-Diagram-Sign-In-With-Email-Code.drawio'
    saved = E.parse(standalone).getroot()[0]
    assert astuple(draw_page(GROUPS[0]['flows'][0], 'email-code')) == astuple(saved)
    check_model(saved)
    paths.append(standalone)
    assert set(OUT.rglob('*.drawio')) == set(paths), 'Unexpected duplicate or missing diagram'
    print(f'PASS: {len(paths)} editable files; 71 group tabs + 5 Report 7 tabs + 1 standalone page')
    print(f'PASS: {len(evidence)} backend function names located in production source; ORM boundary allowlist explicit')
    print('PASS: deterministic models, page bounds, message numbering, references, lifeline names and database boundary')
    return evidence


def astuple(node):
    return node.tag, sorted(node.attrib.items()), tuple(astuple(child) for child in node)


if __name__ == '__main__':
    validate()
