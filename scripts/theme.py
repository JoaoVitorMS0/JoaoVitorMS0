"""Cores, fontes e helpers compartilhados pelos SVGs do perfil."""
import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "profile"
ICONS = json.loads((Path(__file__).resolve().parent / "icons.json").read_text(encoding="utf-8"))

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"

# Vermelho principal: armadura do samurai (#AB1B3A). Dourado: katana e sol.
THEMES = {
    "dark": {
        "text": "#ededec",
        "muted": "#a1a09a",
        "faint": "#8b8a92",
        "border": "#30343a",
        "red": "#AB1B3A",
        "red_text": "#e5546f",
        "red_soft": "#2b1319",
        "red_mid": "#5c1526",
        "gold": "#d9a441",
        "gold_soft": "#2a2215",
        "gold_mid": "#5a4519",
        "paper": "#f1e9dc",
        "ink": "#1d1416",
        "heat": ["#1c2027", "#4a1220", "#7a1a30", "#AB1B3A", "#e5546f"],
    },
    "light": {
        "text": "#1f2328",
        "muted": "#59636e",
        "faint": "#8c959f",
        "border": "#d0d7de",
        "red": "#AB1B3A",
        "red_text": "#AB1B3A",
        "red_soft": "#fbe9ed",
        "red_mid": "#efb8c4",
        "gold": "#9a6b12",
        "gold_soft": "#f8efdc",
        "gold_mid": "#e6cf9c",
        "paper": "#ffffff",
        "ink": "#3a2a2d",
        "heat": ["#ebedf0", "#f3c4ce", "#e07a90", "#c4324f", "#AB1B3A"],
    },
}

REDUCED = "@media (prefers-reduced-motion: no-preference)"


def esc(value):
    return escape(str(value), {'"': "&quot;"})


def text(x, y, value, size=15, weight=400, fill="#000", anchor="start", family=SANS, extra=""):
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}" xml:space="preserve"{extra}>{esc(value)}</text>'
    )


def svg(width, height, title, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
        f'height="{height}" role="img">\n<title>{esc(title)}</title>\n{body}\n</svg>\n'
    )


def write(name, theme, content):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}-{theme}.svg").write_text(content, encoding="utf-8")


def wrap(value, limit):
    lines, line = [], ""
    for word in value.split():
        candidate = (line + " " + word).strip()
        if len(candidate) > limit and line:
            lines.append(line)
            line = word
        else:
            line = candidate
    if line:
        lines.append(line)
    return lines
