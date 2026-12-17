"""Short canvas labels for every state machine tab, keyed by tab name and edge id.

Labels follow rule.md: `Actor event [condition, BR-xx] / action`, at most two short lines,
no code identifiers. The full code-level transition stays in each edge's
`transition-spec` attribute and in the design inventory.

Run: python3 diagrams/09-state-machine/state_labels.py  (relabels both files in place)
"""
from pathlib import Path
import xml.etree.ElementTree as E

HERE = Path(__file__).resolve().parent
LINK = {'e1': 'Researcher requests', 'e2': 'Manager requests changes\n[reason given, BR-07]',
        'e3': 'Manager rejects\n[reason given, BR-07]', 'e4': 'Manager approves [BR-07]',
        'e5': 'Researcher revises', 'e6': 'Researcher accepts\n/ pin approved inputs', 'e7': 'Researcher declines',
        'e8': 'Requester or Manager\nwithdraws', 'e9': 'Requester or Manager\nwithdraws',
        'e10': 'Requester or Manager\nwithdraws'}
LABELS = {
    'Authentication & Account': {'request-code': 'request code', 'submit-code': 'submit code',
                                 'invalid-code': '[else]', 'accept-code': '[code valid]'},
    'Project Workspace': {'e2': 'add data', 'e3': 'remove data', 'e4': 'start run', 'e5': 'runs end',
                          'e6': 'await review', 'e7': 'review done', 'e8': 'runs end', 'e9': 'complete',
                          'e10': 'reopen [has data]', 'e11': 'complete', 'e12': 'reopen [no data]'},
    'Data Management': {'f1': '', 'f2': '[needs approval]', 'f3': '[else]', 'f4': 'approve',
                        'f5': 'add version', 'f6': 'reject', 'f7': 'add version', 'f8': 'reject', 'f9': 'approve'},
    'Workspace Run': {'e5': 'Researcher starts\n[readable data, BR-06]', 'e6': 'Researcher abandons\n[reason given, BR-10]',
                      'e7': 'Researcher stops\n[reason given, BR-10]', 'e8': 'Researcher marks failed\n[reason given, BR-10]',
                      'e9': 'Researcher completes\n/ freeze outputs'},
    'Design Protocol': {'e1': '', 'e2': 'submit', 'e3': 'return', 'e4': 'resubmit', 'e5': 'approve',
                        'e6': 'submit deviation'},
    'Link': LINK,
    'Notifications & Integrations': {'e2': 'send [has message]', 'e3': 'send [no message]', 'e4': 'get result',
                                     'e5': '[sent]', 'e6': '[out of retries]', 'e7': '[else]',
                                     'e8': 'preparation error'},
    'Administration & Monitoring': {'e1': '', 'e2': 'acknowledge', 'e3': 'errors recover'},
    'Workspace Object': {'e0': '', 'e1': '[draft]', 'e2': '[proposed]', 'e3': '[else]', 'e4': 'propose',
                         'e5': 'approve', 'e6': 'reject', 'e7': 'newer version official'},
    'Agent Session': {'e0': '', 'e1': 'send turn', 'e2': 'turn finishes', 'e3': '[awaiting approval]',
                      'e4': '[else]', 'e5': 'decide approvals'},
    'Protocol': {'t0': 'Researcher creates', 't1': 'Researcher submits\n[checks complete, BR-16]',
                 't2': 'Manager returns\n[reason given]', 't3': 'Researcher revises',
                 't4': 'Manager approves [BR-16]\n/ lock version', 't5': 'Researcher changes [BR-22]\n/ record deviation'},
}

# Label positions moved off a crossing line or a bend.
POS = {('Link', 'e2'): '0.65', ('Protocol', 't3'): '0.5', ('Workspace Run', 'e7'): '0.55', ('Workspace Run', 'e8'): '0.55'}


def relabel(diagram):
    """Apply the short labels to one <diagram>; keep the old full text as transition-spec."""
    labels = LABELS.get(diagram.get('name'), {})
    for c in diagram.iter('mxCell'):
        if c.get('edge') == '1' and c.get('id') in labels:
            if not c.get('transition-spec') and c.get('value'):
                c.set('transition-spec', c.get('value'))
            c.set('value', labels[c.get('id')])
            # Offsets were tuned for the old multi-line labels; short labels sit on their line.
            g = c.find('mxGeometry')
            for pt in g.findall("mxPoint[@as='offset']") if g is not None else []:
                g.remove(pt)
            if (diagram.get('name'), c.get('id')) in POS and g is not None:
                g.set('x', POS[(diagram.get('name'), c.get('id'))])


def relabel_file(path):
    tree = E.parse(path)
    for d in tree.getroot().findall('diagram'):
        relabel(d)
    E.indent(tree, space='  ')
    tree.write(path, encoding='utf-8', xml_declaration=True)


if __name__ == '__main__':
    for name in ('State-Machine-Diagrams.drawio', 'State-Machine-Workspace.drawio'):
        relabel_file(HERE / name)
        print(HERE / name)
