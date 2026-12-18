"""Owner of a test = the member who wrote its `def test_...` line, read from git blame."""
import ast
import os
import subprocess

# git author name -> team member as written in the reports
MEMBERS = {
    'danielleit241': 'Lê Vũ Phương Hòa',
    'Tuan Vu': 'Uông Tuấn Vũ',
    'darrenak403': 'Ngô Thành Đạt',
    'thinhtp204': 'Trần Phú Thịnh',
}
_cache = {}


def _authors(path):
    """Author of every line of a file, by line number."""
    if path not in _cache:
        out = subprocess.run(['git', 'blame', '--line-porcelain', os.path.basename(path)],
                             cwd=os.path.dirname(path), capture_output=True, text=True, check=True).stdout
        lines, n = {}, 0
        for row in out.splitlines():
            if row.startswith('author '):
                n += 1
                lines[n] = row[7:]
        _cache[path] = (lines, ast.parse(open(path).read()))
    return _cache[path]


def owner(path, test):
    lines, tree = _authors(path)
    for n in ast.walk(tree):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == test:
            author = lines[n.lineno]  # lineno is the def line, after any decorators
            if author not in MEMBERS:
                raise SystemExit(f'unknown author {author!r} for {path}::{test}')
            return MEMBERS[author]
    raise SystemExit(f'no test {test} in {path}')
