"""Check editable ERDs: pages, endpoints, node/route/label geometry. No render/export.
Usage: python3 validate_erd.py [diagram.drawio ...]
"""

import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def style(c):
    return dict(x.split("=", 1) for x in c.get("style", "").split(";") if "=" in x)


def validate(file):
    tree = ET.parse(file)
    diagrams = tree.findall("diagram")
    assert len(diagrams) == 1, file
    cells = tree.findall(".//mxCell")
    boxes = {}
    errors = []
    ports = {}
    edges = []
    labels = []
    for c in cells:
        if c.get("vertex") == "1" and c.get("parent") == "1":
            g = c.find("mxGeometry")
            boxes[c.get("id")] = tuple(
                float(g.get(k, "0")) for k in ("x", "y", "width", "height")
            )

    def intersects(a, b):
        return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]

    for k, a in boxes.items():
        for j, b in boxes.items():
            if k < j and intersects(
                (a[0], a[1], a[0] + a[2], a[1] + a[3]),
                (b[0], b[1], b[0] + b[2], b[1] + b[3]),
            ):
                errors.append(("nodes", k, j))
    for c in cells:
        if c.get("edge") != "1":
            continue
        s = style(c)
        src, dst = c.get("source"), c.get("target")
        assert src in boxes and dst in boxes

        def port(key, which):
            x, y, w, h = boxes[key]
            return (
                round(x + float(s.get(which + "X", ".5")) * w),
                round(y + float(s.get(which + "Y", ".5")) * h),
            )

        start, end = port(src, "exit"), port(dst, "entry")
        for key, pt in ((src, start), (dst, end)):
            if (key, pt) in ports:
                errors.append(("port", key, pt, c.get("id"), ports[key, pt]))
            ports[key, pt] = c.get("id")
        points = (
            [start]
            + [
                (round(float(p.get("x"))), round(float(p.get("y"))))
                for p in c.findall("./mxGeometry/Array/mxPoint")
            ]
            + [end]
        )
        segs = [(a, b) for a, b in zip(points, points[1:]) if a != b]
        for a, b in segs:
            if a[0] != b[0] and a[1] != b[1]:
                errors.append(("diagonal", c.get("id"), a, b))
            for k, (x, y, w, h) in boxes.items():
                if k in (src, dst):
                    continue
                if (
                    a[0] == b[0]
                    and x < a[0] < x + w
                    and max(min(a[1], b[1]), y) < min(max(a[1], b[1]), y + h)
                ):
                    errors.append(("transit", c.get("id"), k))
                if (
                    a[1] == b[1]
                    and y < a[1] < y + h
                    and max(min(a[0], b[0]), x) < min(max(a[0], b[0]), x + w)
                ):
                    errors.append(("transit", c.get("id"), k))
        for eid, eseq in edges:
            for a, b in segs:
                for q, r in eseq:
                    if a[0] == b[0] == q[0] == r[0] and max(
                        min(a[1], b[1]), min(q[1], r[1])
                    ) < min(max(a[1], b[1]), max(q[1], r[1])):
                        errors.append(("shared", c.get("id"), eid))
                    if a[1] == b[1] == q[1] == r[1] and max(
                        min(a[0], b[0]), min(q[0], r[0])
                    ) < min(max(a[0], b[0]), max(q[0], r[0])):
                        errors.append(("shared", c.get("id"), eid))
        edges.append((c.get("id"), segs))
        child = next(
            (
                q
                for q in cells
                if q.get("parent") == c.get("id") and q.get("vertex") == "1"
            ),
            None,
        )
        text = c.get("value") or (child.get("value") if child is not None else "")
        if not text:
            continue
        geo = child.find("mxGeometry") if child is not None else c.find("mxGeometry")
        total = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in segs)
        distance = (float(geo.get("x", "0")) + 1) * total / 2
        for a, b in segs:
            length = abs(a[0] - b[0]) + abs(a[1] - b[1])
            if distance <= length:
                f = distance / length
                cx, cy = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
                break
            distance -= length
        w, h = len(text) * 5.6 + 8, 14
        if child is not None and style(child).get("horizontal") == "0":
            w, h = h, w
        labels.append((c.get("id"), (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)))
    for i, (eid, rect) in enumerate(labels):
        for other, other_rect in labels[i + 1 :]:
            if intersects(rect, other_rect):
                errors.append(("label/label", eid, other))
        for key, (x, y, w, h) in boxes.items():
            if intersects(rect, (x - 2, y - 2, x + w + 2, y + h + 2)):
                errors.append(("label/node", eid, key))
        for other, segs in edges:
            if other == eid:
                continue
            for a, b in segs:
                if intersects(
                    rect,
                    (
                        min(a[0], b[0]) - 0.5,
                        min(a[1], b[1]) - 0.5,
                        max(a[0], b[0]) + 0.5,
                        max(a[1], b[1]) + 0.5,
                    ),
                ):
                    errors.append(("label/line", eid, other))
    print(
        Path(file).name,
        len(boxes),
        "nodes",
        len(edges),
        "edges",
        len(errors),
        "geometry errors",
    )
    if errors:
        print(errors[:20])
    return len(errors)


here = Path(__file__).resolve().parent
files = [Path(f) for f in sys.argv[1:]] or [
    *here.glob("*.drawio"),
    *(here.parent / "06-database").glob("*.drawio"),
]
raise SystemExit(bool(sum(validate(f) for f in files)))
