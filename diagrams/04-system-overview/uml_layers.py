"""Shared kit for the UML 2 layered overview figures: «layer» packages, «component» boxes with
a coloured tech icon, protocol-labelled connectors and the draw.io writer."""
import base64
from pathlib import Path
from xml.sax.saxutils import escape

ICONS = Path(__file__).parent / "icons"
PKG = ("shape=folder;tabWidth=230;tabHeight=26;tabPosition=left;html=1;whiteSpace=wrap;"
       "fontFamily=Arial;fontSize=14;fontColor=#000000;fillColor=#FFFFFF;strokeColor=#000000;"
       "verticalAlign=top;align=left;spacingLeft=10;spacingTop=2;")
COMP = ("rounded=0;html=1;whiteSpace=wrap;fontFamily=Arial;fontSize=13;fontColor=#000000;"
        "fillColor=#FFFFFF;strokeColor=#000000;align=left;verticalAlign=middle;spacingLeft=50;")
FRAME = ("rounded=0;html=1;fontFamily=Arial;fontSize=14;fontColor=#000000;fillColor=none;"
         "strokeColor=#000000;dashed=1;verticalAlign=top;align=right;spacingRight=10;")
EDGE = ("edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;fontFamily=Arial;fontSize=12;"
        "fontColor=#000000;strokeColor=#000000;endArrow=open;endSize=10;labelBackgroundColor=#FFFFFF;")

X0, CW, CH, GAP = 70, 300, 64, 70
cells, edges = [], []
W = 4 * CW + 3 * GAP + 80


#: Brand colours (Simple Icons hex) for logos; one muted blue for the generic Tabler outlines.
BRAND = {"si-nextdotjs": "#000000", "si-fastapi": "#009688", "si-postgresql": "#4169E1",
         "si-cloudflare": "#F38020", "si-google": "#4285F4", "si-googledrive": "#1FA463",
         "si-resend": "#000000", "si-openai": "#10A37F", "si-python": "#3776AB",
         "si-githubactions": "#2088FF", "si-docker": "#2496ED", "di-dokploy": "#5B3CC4"}
GENERIC = "#2563EB"


def icon_svg(ic):
    """The icon as SVG text with its colour applied: fill for brand logos, stroke for outlines."""
    svg = (ICONS / f"{ic}.svg").read_text()
    if ic.startswith("tb-"):
        return svg.replace("currentColor", GENERIC)
    c = BRAND[ic]
    svg = svg.replace('fill="black"', f'fill="{c}"').replace('stroke="black"', f'stroke="{c}"')
    return svg.replace("<svg ", f'<svg fill="{c}" ', 1)


def col(i):
    return X0 + 40 + i * (CW + GAP)


def package(cid, name, y, rows):
    h = 46 + rows * (CH + 20)
    cells.append((cid, f"&lt;b&gt;«layer» {escape(name)}&lt;/b&gt;", PKG, (X0, y, 4 * CW + 3 * GAP + 80, h)))
    return y + h


def comp(cid, name, tech, ic, c, y, row=0):
    x, yy = col(c), y + 40 + row * (CH + 20)
    v = f"«component»&lt;br&gt;&lt;b&gt;{escape(name)}&lt;/b&gt; : {escape(tech)}"
    cells.append((cid, v, COMP, (x, yy, CW, CH)))
    data = base64.b64encode(icon_svg(ic).encode()).decode()
    cells.append((cid + "_i", "", f"shape=image;html=1;aspect=fixed;image=data:image/svg+xml,{data};",
                  (x + 10, yy + CH / 2 - 15, 30, 30)))


def edge(cid, s, t, label, extra="", pts=()):
    edges.append((cid, s, t, escape(label), EDGE + extra, pts))




def bend(cid, side_x, src_cid, src_fy, dst_cid, dst_fy):
    """Route edge cid through x=side_x, from a height of its source to a height of its target."""
    geo = {c[0]: c[3] for c in cells}
    y = lambda c, f: geo[c][1] + geo[c][3] * f
    i = next(i for i, e in enumerate(edges) if e[0] == cid)
    edges[i] = edges[i][:5] + ([(side_x, y(src_cid, src_fy)), (side_x, y(dst_cid, dst_fy))],)


def write(path, diagram_id, name, height):
    out = [f'<mxfile host="drawio"><diagram id="{diagram_id}" name="{name}"><mxGraphModel '
           f'grid="1" gridSize="10" page="1" pageWidth="{W + 200}" pageHeight="{height}" background="#FFFFFF">'
           '<root><mxCell id="0" /><mxCell id="1" parent="0" />']
    for cid, v, st, (x, yy, w, h) in cells:
        out.append(f'<mxCell id="{cid}" value="{v}" style="{st}" vertex="1" parent="1">'
                   f'<mxGeometry x="{x}" y="{yy}" width="{w}" height="{h}" as="geometry" /></mxCell>')
    for cid, s, t, v, st, pts in edges:
        arr = "".join(f'<mxPoint x="{px}" y="{py}" />' for px, py in pts)
        arr = f'<Array as="points">{arr}</Array>' if arr else ""
        out.append(f'<mxCell id="{cid}" value="{v}" style="{st}" edge="1" parent="1" source="{s}" '
                   f'target="{t}"><mxGeometry relative="1" as="geometry">{arr}</mxGeometry></mxCell>')
    out.append("</root></mxGraphModel></diagram></mxfile>")
    Path(path).write_text("".join(out))
