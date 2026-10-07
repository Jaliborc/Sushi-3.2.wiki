#!/usr/bin/env python3
"""Render the Sushi-3.2 class hierarchy as a dependency graph (SVG).
Single-column, tall layout: tighter horizontal spacing and wider row
gaps so the result is noticeably taller than it is wide. No external
dependencies. Edges point child -> parent (inheritance)."""
import sys

NODES = {
    "Base":            (["Poncho"],    "#fdeef0", "#c96a7e", "#8f3b4d", "abstract"),
    "Callable":        (["Base"],      "#fdeef0", "#c96a7e", "#8f3b4d", "abstract"),
    "Tipped":          (["Callable"],  "#fdeef0", "#c96a7e", "#8f3b4d", "abstract"),
    "Labeled":         (["Tipped"],    "#fdeef0", "#c96a7e", "#8f3b4d", "abstract"),
    "Clickable":       (["Tipped"],    "#eef9f0", "#6aa57e", "#3b7a4d", "abstract"),
    "TextedClickable": (["Clickable"], "#eef9f0", "#6aa57e", "#3b7a4d", "abstract"),
    "RedButton":       (["TextedClickable"], "#eef9f0", "#6aa57e", "#3b7a4d", ""),
    "GrayButton":      (["RedButton"], "#eef9f0", "#6aa57e", "#3b7a4d", ""),
    "HelpButton":      (["Clickable"], "#eef9f0", "#6aa57e", "#3b7a4d", ""),
    "Header":          (["Clickable"], "#eef9f0", "#6aa57e", "#3b7a4d", ""),
    "ExpandHeader":    (["Clickable"], "#eef9f0", "#6aa57e", "#3b7a4d", ""),
    "Check":           (["TextedClickable"], "#eef9f0", "#6aa57e", "#3b7a4d", ""),
    "IconCheck":       (["Check"],     "#eef9f0", "#6aa57e", "#3b7a4d", ""),
    "ExpandCheck":     (["Check"],     "#eef9f0", "#6aa57e", "#3b7a4d", ""),
    "ColorPicker":     (["TextedClickable"], "#eef9f0", "#6aa57e", "#3b7a4d", ""),
    "DropButton":      (["Clickable"], "#fbf3e8", "#c9a24a", "#8a6d25", ""),
    "Dropdown":        (["Group"],     "#fbf3e8", "#c9a24a", "#8a6d25", ""),
    "DropChoice":      (["Labeled"],   "#fbf3e8", "#c9a24a", "#8a6d25", ""),
    "Editable":        (["Labeled"],   "#f0f0fb", "#7e7ec9", "#4d4d8f", "abstract"),
    "BoxEdit":         (["Editable"],  "#f0f0fb", "#7e7ec9", "#4d4d8f", ""),
    "DarkEdit":        (["Editable"],  "#f0f0fb", "#7e7ec9", "#4d4d8f", ""),
    "Group":           (["Callable"],  "#efeaf6", "#9a7ec9", "#5d4d8f", ""),
    "FauxScroll":      (["Group"],     "#efeaf6", "#9a7ec9", "#5d4d8f", ""),
    "OptionsGroup":    (["Group"],     "#efeaf6", "#9a7ec9", "#5d4d8f", ""),
    "Popup":           (["Group"],     "#efeaf6", "#9a7ec9", "#5d4d8f", ""),
    "Glowbox":         (["Callable"],  "#eef6fa", "#5f9fc9", "#2f6a8f", ""),
    "Slider":          (["Labeled"],   "#eef6fa", "#5f9fc9", "#2f6a8f", ""),
    "Poncho":          ([],            "#f5efe4", "#b09a5f", "#7a6a35", "Poncho-2.0"),
}
EXTRA = [("Dropdown", "DropButton", "ButtonClass"),
         ("DropButton", "Dropdown", "SetSublevel"),
         ("DropChoice", "Dropdown", "opens")]

def parents(n): return NODES[n][0]

layer = {}
def depth(n):
    if n in layer: return layer[n]
    p = parents(n)
    d = 0 if not p else 1 + max(depth(x) for x in p)
    layer[n] = d
    return d
for n in NODES: depth(n)
maxd = max(layer.values())

levels = {}
for n, d in layer.items(): levels.setdefault(d, []).append(n)
order = {d: sorted(levels[d]) for d in range(maxd + 1)}

def posmap():
    m = {}
    for d in range(maxd + 1):
        for i, n in enumerate(order[d]): m[n] = i
    return m
for _ in range(8):
    for d in range(1, maxd + 1):
        pm = posmap()
        def bc(n, pm=pm):
            p = [x for x in parents(n) if x in pm]
            return sum(pm[x] for x in p) / len(p) if p else pm[n]
        order[d].sort(key=lambda n: (bc(n), n))

NODE_W, NODE_H, GAP_X, GAP_Y, MARGIN = 138, 50, 34, 150, 30
n_cols = max(len(v) for v in levels.values())
W = MARGIN * 2 + n_cols * NODE_W + (n_cols - 1) * GAP_X
H = MARGIN * 2 + (maxd + 1) * NODE_H + maxd * GAP_Y
x, y = {}, {}
for d in range(maxd + 1):
    row = order[d]
    row_w = len(row) * NODE_W + (len(row) - 1) * GAP_X
    x0 = MARGIN + (W - MARGIN * 2 - row_w) / 2
    for i, n in enumerate(row):
        x[n] = x0 + i * (NODE_W + GAP_X)
        y[n] = MARGIN + d * (NODE_H + GAP_Y)

out = []
A = out.append
A(f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(W)}" height="{int(H)}" '
  f'viewBox="0 0 {int(W)} {int(H)}" font-family="Helvetica, Arial, sans-serif">')
A(f'<rect x="0" y="0" width="{int(W)}" height="{int(H)}" fill="#ffffff"/>')
A('<defs>'
  '<marker id="ar" markerWidth="10" markerHeight="10" refX="8" refY="3.5" orient="auto" markerUnits="userSpaceOnUse">'
  '<path d="M0,0 L8,3.5 L0,7 Z" fill="#93a6c4"/></marker>'
  '<marker id="ax" markerWidth="10" markerHeight="10" refX="8" refY="3.5" orient="auto" markerUnits="userSpaceOnUse">'
  '<path d="M0,0 L8,3.5 L0,7 Z" fill="#c9a24a"/></marker></defs>')

# Legend box (top-right)
lw, lh, lx, ly = 300, 56, W - MARGIN - 300, MARGIN
A(f'<rect x="{lx:.0f}" y="{ly:.0f}" width="{lw}" height="{lh}" rx="8" fill="#f6f8fb" stroke="#c8d2e0" stroke-width="1"/>')
A(f'<line x1="{lx+18:.0f}" y1="{ly+20:.0f}" x2="{lx+52:.0f}" y2="{ly+20:.0f}" stroke="#93a6c4" stroke-width="1.6" marker-end="url(#ar)"/>')
A(f'<text x="{lx+60:.0f}" y="{ly+24:.0f}" font-size="12" fill="#3a4a63">inheritance (child → parent)</text>')
A(f'<line x1="{lx+18:.0f}" y1="{ly+38:.0f}" x2="{lx+52:.0f}" y2="{ly+38:.0f}" stroke="#c9a24a" stroke-width="1.5" stroke-dasharray="5,4" marker-end="url(#ax)"/>')
A(f'<text x="{lx+60:.0f}" y="{ly+42:.0f}" font-size="12" fill="#3a4a63">other relationships</text>')

def curve(ax, ay, bx, by):
    dy = (by - ay) / 2
    return f"M {ax:.1f} {ay:.1f} C {ax:.1f} {ay+dy:.1f}, {bx:.1f} {by-dy:.1f}, {bx:.1f} {by:.1f}"

A('<g>')
for n, (p, *_s) in NODES.items():
    for pp in p:
        ax, ay = x[n] + NODE_W / 2, y[n] + NODE_H
        bx, by = x[pp] + NODE_W / 2, y[pp]
        A(f'<path d="{curve(ax, ay, bx, by)}" fill="none" stroke="#93a6c4" stroke-width="1.6" marker-end="url(#ar)"/>')
for (a, b, lab) in EXTRA:
    ax, ay = x[a] + NODE_W / 2, y[a] + NODE_H
    bx, by = x[b] + NODE_W / 2, y[b]
    off = 20
    A(f'<path d="{curve(ax-off, ay, bx-off, by)}" fill="none" stroke="#c9a24a" stroke-width="1.5" stroke-dasharray="5,4" marker-end="url(#ax)"/>')
    A(f'<text x="{ax-off-5:.1f}" y="{(ay+by)/2:.1f}" text-anchor="end" font-size="10" font-style="italic" fill="#8a6d25">{lab}</text>')
A('</g>')

A('<g>')
for n, (p, fill, edge, fg, sub) in NODES.items():
    cx, cy = x[n], y[n]
    A(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{NODE_W}" height="{NODE_H}" rx="8" fill="{fill}" stroke="{edge}" stroke-width="1.6"/>')
    if sub:
        A(f'<text x="{cx+NODE_W/2:.1f}" y="{cy+NODE_H/2-1:.1f}" text-anchor="middle" font-size="14" font-weight="bold" fill="{fg}">{n}</text>')
        A(f'<text x="{cx+NODE_W/2:.1f}" y="{cy+NODE_H/2+15:.1f}" text-anchor="middle" font-size="10.5" font-style="italic" fill="{fg}">{sub}</text>')
    else:
        A(f'<text x="{cx+NODE_W/2:.1f}" y="{cy+NODE_H/2+5:.1f}" text-anchor="middle" font-size="14" font-weight="bold" fill="{fg}">{n}</text>')
A('</g>')
A('</svg>')

path = sys.argv[1] if len(sys.argv) > 1 else "dependency-graph.svg"
with open(path, "w", encoding="utf-8") as f:
    f.write('\n'.join(out))
print("wrote", path, f"{int(W)}x{int(H)}")
