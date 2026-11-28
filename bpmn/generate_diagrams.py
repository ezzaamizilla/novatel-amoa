#!/usr/bin/env python3
"""Génère les diagrammes BPMN simplifiés (SVG) du cas NovaTel."""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent / "exports"
OUT.mkdir(parents=True, exist_ok=True)

W = 780
COL_X = [20, 205, 390, 575]
COL_W = 165
NODE_W = 125
NODE_H = 44
ROW_Y = [58, 116, 174, 232, 290, 348]


def esc(text):
    return escape(str(text))


def svg_start(height):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" viewBox="0 0 {W} {height}" font-family="Segoe UI, Arial, sans-serif">
<defs>
  <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M 0 0 L 10 5 L 0 10 z" fill="#5c677d"/>
  </marker>
  <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
    <feDropShadow dx="0" dy="1" stdDeviation="1.2" flood-color="#0b2545" flood-opacity="0.10"/>
  </filter>
</defs>
<rect x="0" y="0" width="{W}" height="{height}" fill="#ffffff"/>
'''


def svg_end():
    return "</svg>\n"


def lanes(names, colors, bgs, height):
    out = []
    for i, name in enumerate(names):
        x = COL_X[i]
        out.append(f'<rect x="{x}" y="10" width="{COL_W}" height="28" rx="6" fill="{colors[i]}"/>')
        fs = 10.5 if len(name) > 14 else 12
        out.append(f'<text x="{x + COL_W/2}" y="28" text-anchor="middle" font-size="{fs}" font-weight="700" fill="#ffffff">{esc(name)}</text>')
        out.append(f'<rect x="{x}" y="40" width="{COL_W}" height="{height-58}" rx="8" fill="{bgs[i]}" stroke="#d9e2ec" stroke-width="1"/>')
    return "\n".join(out)


def node(col, row, lines, kind="task", dashed=False, fill="#ffffff", stroke="#1d4e89"):
    x = COL_X[col] + (COL_W - NODE_W) / 2
    y = ROW_Y[row]
    if kind in ("start", "end"):
        cx, cy, r = COL_X[col] + COL_W / 2, y + NODE_H / 2, 15
        color = "#2a9d8f" if kind == "start" else "#d1495b"
        out = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" stroke="#ffffff" stroke-width="2" filter="url(#shadow)"/>']
        if kind == "start":
            out.append(f'<text x="{cx - r - 8}" y="{cy + 3.5}" text-anchor="end" font-size="9.5" fill="#5c677d">{esc(lines[0])}</text>')
        else:
            for i, line in enumerate(lines):
                out.append(f'<text x="{cx}" y="{cy + r + 13 + i*11}" text-anchor="middle" font-size="9.5" fill="#5c677d">{esc(line)}</text>')
        return "\n".join(out)
    dash = ' stroke-dasharray="5 4"' if dashed else ""
    out = [f'<rect x="{x}" y="{y}" width="{NODE_W}" height="{NODE_H}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.4"{dash} filter="url(#shadow)"/>']
    n = len(lines)
    fs = 11.5 if n <= 2 else 10.2
    lh = 13 if n <= 2 else 11.8
    start_y = y + NODE_H / 2 - (n - 1) * lh / 2 + 4
    for i, line in enumerate(lines):
        out.append(f'<text x="{x + NODE_W/2}" y="{start_y + i*lh}" text-anchor="middle" font-size="{fs}" font-weight="600" fill="#14213d">{esc(line)}</text>')
    return "\n".join(out)


def arrow(points, dashed=False, color="#5c677d", width=1.5):
    d = " ".join(f"{x},{y}" for x, y in points)
    dash = ' stroke-dasharray="5 4"' if dashed else ""
    return f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dash} marker-end="url(#arrow)" stroke-linejoin="round" stroke-linecap="round"/>'


def irritant(col, row):
    x = COL_X[col] + (COL_W + NODE_W) / 2 - 6
    y = ROW_Y[row] - 6
    return (
        f'<circle cx="{x}" cy="{y}" r="8" fill="#d1495b" stroke="#ffffff" stroke-width="1.5"/>'
        f'<text x="{x}" y="{y + 3.5}" text-anchor="middle" font-size="10" font-weight="800" fill="#ffffff">!</text>'
    )


def legend_and_caption(height, text):
    return (
        f'<circle cx="34" cy="{height-24}" r="7" fill="#d1495b"/>'
        f'<text x="34" y="{height-20.5}" text-anchor="middle" font-size="9" font-weight="800" fill="#fff">!</text>'
        f'<text x="47" y="{height-20}" font-size="8.5" fill="#5c677d">Point de friction identifié</text>'
        f'<text x="20" y="{height-7}" font-size="8.5" fill="#8a99ad">{esc(text)}</text>'
    )


def build_as_is():
    height = 340
    names = ["Client", "Agent", "Back-office", "Reporting"]
    colors = ["#0b2545", "#1d4e89", "#b5651d", "#5c677d"]
    bgs = ["#f4f9ff", "#f7faff", "#fff9f3", "#f7f9fb"]
    parts = [svg_start(height), lanes(names, colors, bgs, height)]
    parts += [
        node(0, 0, ["Début"], kind="start"),
        node(0, 1, ["Déposer la", "réclamation"], fill="#e6f6ff", stroke="#00a6fb"),
        node(1, 0, ["Identifier", "le client"]),
        node(1, 1, ["Chercher dans", "les outils"]),
        node(1, 2, ["Créer un ticket", "(parfois)"], dashed=True),
        node(1, 3, ["Transférer au", "back-office"]),
        node(2, 0, ["Investiguer"], fill="#fff1e4", stroke="#f4a261"),
        node(2, 1, ["Répondre", "(parfois)"], dashed=True, fill="#fff1e4", stroke="#f4a261"),
        node(2, 2, ["Clôturer", "(parfois)"], dashed=True, fill="#fff1e4", stroke="#f4a261"),
        node(3, 0, ["Extraire les", "données"], fill="#eef2f7", stroke="#5c677d"),
        node(3, 1, ["Consolider", "sous Excel"], fill="#eef2f7", stroke="#5c677d"),
        node(3, 2, ["Traitée", "ou perdue"], kind="end"),
    ]
    parts += [
        arrow([(102.5, 95), (102.5, 116)]),
        arrow([(165, 140), (185, 140), (185, 80), (225, 80)]),
        arrow([(287.5, 102), (287.5, 116)]),
        arrow([(287.5, 160), (287.5, 174)]),
        arrow([(287.5, 218), (287.5, 232)]),
        arrow([(350, 254), (370, 254), (370, 80), (410, 80)]),
        arrow([(472.5, 102), (472.5, 116)]),
        arrow([(472.5, 160), (472.5, 174)]),
        arrow([(535, 196), (555, 196), (555, 80), (595, 80)]),
        arrow([(657.5, 102), (657.5, 116)]),
        arrow([(720, 138), (735, 138), (735, 196), (692.5, 196)]),
    ]
    parts += [
        irritant(1, 1), irritant(1, 2), irritant(1, 3),
        irritant(2, 1), irritant(2, 2), irritant(3, 1),
    ]
    parts.append(legend_and_caption(height, "AS-IS · 4 canaux, outils séparés, aucun pilotage unifié — cas d'étude fictif"))
    parts.append(svg_end())
    return "\n".join(parts)


def build_to_be():
    height = 460
    names = ["Client", "Agent", "Système", "Back-office / Superviseur"]
    colors = ["#0b2545", "#1d4e89", "#00a6fb", "#b5651d"]
    bgs = ["#f4f9ff", "#f7faff", "#f0fbff", "#fff9f3"]
    parts = [svg_start(height), lanes(names, colors, bgs, height)]
    parts += [
        node(0, 0, ["Début"], kind="start"),
        node(0, 1, ["Réclamation", "4 canaux"], fill="#e6f6ff", stroke="#00a6fb"),
        node(1, 0, ["Qualifier"]),
        node(1, 1, ["Traiter avec", "la base de", "connaissances"]),
        node(1, 2, ["Clôturer"]),
        node(2, 0, ["Ticket unique"], fill="#e6f6ff", stroke="#00a6fb"),
        node(2, 1, ["Vision 360"], fill="#e6f6ff", stroke="#00a6fb"),
        node(2, 2, ["Priorité", "impact × urgence"], fill="#e6f6ff", stroke="#00a6fb"),
        node(2, 3, ["Routage", "automatique"], fill="#e6f6ff", stroke="#00a6fb"),
        node(2, 4, ["Chrono SLA"], fill="#e6f6ff", stroke="#00a6fb"),
        node(3, 0, ["Alerte 80 %", "escalade 100 %"], fill="#fff1e4", stroke="#f4a261"),
        node(3, 1, ["Investiguer", "si besoin"], fill="#fff1e4", stroke="#f4a261"),
        node(3, 2, ["Résoudre"], fill="#fff1e4", stroke="#f4a261"),
        node(3, 3, ["CSAT /", "Dashboard"], fill="#eef2f7", stroke="#5c677d"),
        node(3, 4, ["Fin"], kind="end"),
    ]
    parts += [
        arrow([(102.5, 95), (102.5, 116)]),
        arrow([(165, 140), (185, 140), (185, 50), (472.5, 50), (472.5, 58)]),
        arrow([(410, 80), (350, 80)]),
        arrow([(287.5, 102), (287.5, 116)]),
        arrow([(287.5, 160), (287.5, 174)]),
        arrow([(287.5, 218), (287.5, 360), (575, 360), (575, 256), (595, 256)]),
        arrow([(720, 256), (735, 256), (735, 370), (692.5, 370)]),
    ]
    parts += [
        arrow([(410, 140), (350, 140)], dashed=True, color="#00a6fb"),
        arrow([(410, 312), (390, 312), (390, 210), (350, 210)], dashed=True, color="#00a6fb"),
        arrow([(657.5, 102), (657.5, 116)]),
        arrow([(657.5, 160), (657.5, 174)]),
        arrow([(595, 198), (595, 225), (330, 225), (330, 218)], dashed=True, color="#f4a261"),
    ]
    parts.append(legend_and_caption(height, "TO-BE · parcours omnicanal, priorisation objective, SLA et pilotage — cas d'étude fictif"))
    parts.append(svg_end())
    return "\n".join(parts)


if __name__ == "__main__":
    (OUT / "as_is.svg").write_text(build_as_is(), encoding="utf-8")
    (OUT / "to_be.svg").write_text(build_to_be(), encoding="utf-8")
    print("SVG générés :", OUT / "as_is.svg", OUT / "to_be.svg")
