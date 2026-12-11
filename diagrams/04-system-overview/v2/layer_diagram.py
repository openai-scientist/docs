"""Shared drawing kit for the layered overview diagrams: colour bands, cards with an icon, a
spine of arrows between layers and the draw.io XML writer."""
import base64
import os
from pathlib import Path
from xml.sax.saxutils import escape

ICONS = Path(__file__).parent.parent / "icons"

FRAME = ("rounded=0;html=1;whiteSpace=wrap;fontFamily=Arial;fontColor={c};fontSize=16;"
         "fillColor=none;strokeColor={c};strokeWidth=1.5;dashed=1;verticalAlign=top;"
         "align=right;spacingRight=14;spacingTop=6;")
CARD = ("rounded=1;arcSize=8;html=1;whiteSpace=wrap;fontFamily=Arial;fontColor=#000000;fontSize=11;"
        "fillColor=#FFFFFF;strokeColor={line};strokeWidth=1;align=left;verticalAlign=middle;"
        "spacingLeft=56;spacingRight=6;")
EDGE = ("edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;fontFamily=Arial;fontColor=#000000;"
        "fontSize=13;strokeColor=#545B64;strokeWidth=1.25;endArrow=block;endFill=1;"
        "labelBackgroundColor=#FFFFFF;")
LAYER = ("rounded=1;arcSize=4;html=1;whiteSpace=wrap;fillColor={fill};strokeColor={line};"
         "strokeWidth=1.25;")
TAB = ("rounded=1;arcSize=10;html=1;whiteSpace=wrap;fontFamily=Arial;fontColor={line};fontSize=15;"
       "fillColor={tab};strokeColor=none;align=center;verticalAlign=middle;")

#: name: (band fill, line and text, tab fill)
COLOURS = {
    "grey": ("#F7F8FA", "#5B6573", "#E6E9EE"),
    "violet": ("#F7F3FF", "#7C3AED", "#E9DDFF"),
    "blue": ("#F2F7FF", "#2563EB", "#DBE8FF"),
    "amber": ("#FFF9EE", "#B45309", "#FDEBC8"),
    "green": ("#F1FAF4", "#15803D", "#D5F0DE"),
    "teal": ("#EFFAFA", "#0F766E", "#CDEFEC"),
}

#: LAYER_WIDTH widens every band, for a landscape copy on a slide.
X0, TAB_W, GAP, ROW, PAD = 60, 190, 26, 110, 20
WIDTH = int(os.environ.get("LAYER_WIDTH", "1460"))
#: LAYER_FONT scales every font, for the same landscape copy.
FONT = float(os.environ.get("LAYER_FONT", "1"))


def pt(size):
    return round(size * FONT)
#: The x of the arrow spine as a fraction of a band's width (the middle of the tabs).
SPINE = f"exitX={(10 + TAB_W / 2) / WIDTH:.3f};exitY=1;entryX={(10 + TAB_W / 2) / WIDTH:.3f};entryY=0;"


class Diagram:
    def __init__(self, diagram_id, name):
        self.id, self.name, self.cells, self.label_at = diagram_id, name, [], {}

    def frame(self, cid, title, x, y, w, h, colour):
        self.cells.append((cid, f"&lt;b&gt;{escape(title)}&lt;/b&gt;",
                           FRAME.format(c=colour).replace("fontSize=16", f"fontSize={pt(16)}"),
                           (x, y, w, h), None))

    def card(self, cid, title, sub, x, y, w, h, ic, line):
        value = (f"&lt;b style='font-size:{pt(16)}px'&gt;{escape(title)}&lt;/b&gt;&lt;br&gt;"
                 f"&lt;span style='font-size:{pt(13)}px'&gt;{escape(sub)}&lt;/span&gt;")
        self.cells.append((cid, value, CARD.format(line=line), (x, y, w, h), None))
        data = base64.b64encode((ICONS / f"{ic}.svg").read_bytes()).decode()
        self.cells.append((cid + "_i", "", "shape=image;html=1;imageAspect=1;aspect=fixed;"
                           f"image=data:image/svg+xml,{data};", (x + 12, y + h / 2 - 16, 32, 32), None))

    def band(self, cid, number, name, y, colour, rows):
        """A layer: a tinted band, a tab with its number and name, and rows of cards that share
        the band's width. Returns the y just below the band."""
        fill, line, tab = COLOURS[colour]
        h = PAD * 2 + ROW * len(rows) - (ROW - 90)
        self.cells.append((cid, "", LAYER.format(fill=fill, line=line), (X0, y, WIDTH, h), None))
        label = (f"&lt;span style='font-size:{pt(26)}px'&gt;&lt;b&gt;{number}&lt;/b&gt;&lt;/span&gt;"
                 f"&lt;br&gt;&lt;b&gt;{escape(name)}&lt;/b&gt;")
        self.cells.append((cid + "_t", label, TAB.format(line=line, tab=tab).replace("fontSize=15", f"fontSize={pt(15)}"),
                           (X0 + 10, y + 10, TAB_W, h - 20), None))
        left = X0 + TAB_W + 40
        room = X0 + WIDTH - PAD - left
        for r, parts in enumerate(rows):
            w = (room - GAP * (len(parts) - 1)) / len(parts)
            for i, (title, sub, ic) in enumerate(parts):
                self.card(f"{cid}_{r}_{i}", title, sub, left + i * (w + GAP), y + PAD + r * ROW,
                          w, 90, ic, line)
        return y + h

    def edge(self, cid, src, dst, label, style=SPINE, points=(), label_at=None):
        self.cells.append((cid, escape(label), EDGE.replace("fontSize=13", f"fontSize={pt(13)}") + style,
                           None, (src, dst, points)))
        if label_at is not None:
            self.label_at[cid] = f'x="{label_at}"'

    def write(self, path, width, height):
        out = [f'<mxfile host="drawio"><diagram id="{self.id}" name="{self.name}">'
               '<mxGraphModel dx="1640" dy="1040" grid="1" gridSize="10" guides="1" tooltips="1" '
               f'connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{width}" '
               f'pageHeight="{height}" background="#FFFFFF" math="0" shadow="0"><root>'
               '<mxCell id="0" /><mxCell id="1" parent="0" />']
        for cid, value, style, geo, link in self.cells:
            if geo:
                x, y, w, h = geo
                out.append(f'<mxCell id="{cid}" value="{value}" style="{style}" vertex="1" '
                           f'parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" '
                           'as="geometry" /></mxCell>')
            else:
                src, dst, pts = link
                arr = "".join(f'<mxPoint x="{px}" y="{py}" />' for px, py in pts)
                arr = f'<Array as="points">{arr}</Array>' if arr else ""
                out.append(f'<mxCell id="{cid}" value="{value}" style="{style}" edge="1" '
                           f'parent="1" source="{src}" target="{dst}"><mxGeometry '
                           f'{self.label_at.get(cid, "")} relative="1" as="geometry">{arr}'
                           '</mxGeometry></mxCell>')
        out.append("</root></mxGraphModel></diagram></mxfile>")
        Path(path).write_text("".join(out))
