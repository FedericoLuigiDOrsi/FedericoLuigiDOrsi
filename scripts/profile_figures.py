#!/usr/bin/env python3
"""Hero animato e griglia strumenti del profilo, fatti con portfolio-kit (tema dirtytag).
Uso: PORTFOLIO_KIT=/percorso/portfolio-kit python3 scripts/profile_figures.py
Font incorporati dal kit (subset OFL), niente servizi esterni. Avatar: scripts/banner/avatar.png"""
import os, pathlib, sys
import numpy as np
from PIL import Image

KIT = pathlib.Path(os.environ.get("PORTFOLIO_KIT", "/home/user/portfolio-kit"))
sys.path.insert(0, str(KIT))
import kit

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
GRID, CELL, H = 30, 10, 440

# Saluti che ruotano nell'hero (solo caratteri latini: il subset dei font del kit non ha altro)
PHRASES = ["Ciao", "Hello", "Uè", "Hola", "Bonjour", "Hallo", "Olá", "Aloha", "Merhaba", "Hej", "Witaj", "Salve"]

COLS = ["DirtyTag", "Civilia", "Madeira", "Matrimonio", "Second Brain"]
# (strumento, riga, celle). DA VERIFICARE con Fè prima di pubblicare.
ROWS = [
    ("n8n", "il collante, anche quando non servirebbe", {0, 4}),
    ("Airtable", "il database che non sembra un database", {0, 2, 3}),
    ("Claude", "il collega che non dorme", {0, 2, 4}),
    ("JavaScript", "quando il no-code finisce", {1, 2, 3}),
    ("Python", "script piccoli, uno scopo ciascuno", {4}),
    ("Vercel", "dove vive quello che mostro", {2, 3}),
    ("Obsidian", "la testa, ma con i link", {4}),
]


def dots():
    im = Image.open(ROOT / "scripts/banner/avatar.png").convert("L").resize((GRID, GRID), Image.LANCZOS)
    a = np.asarray(im).astype(float) / 255
    return [(x, y, round(CELL / 2 * min((1 - a[y, x]) * 1.15, 1), 2))
            for y in range(GRID) for x in range(GRID) if 1 - a[y, x] >= 0.12]


def hero(c):
    t = c.t
    ox, oy = 80, (H - GRID * CELL) // 2
    d = "".join(
        f'<circle class="d" style="animation-delay:{round((x + y) / (2 * GRID) * 1.6, 2)}s" '
        f'cx="{ox + x * CELL + CELL / 2}" cy="{oy + y * CELL + CELL / 2}" r="{r}"/>' for x, y, r in dots())
    tx = ox + GRID * CELL + 80
    n = len(PHRASES); slot = 2.6; life = round(slot * n, 1)
    p = round(100 / n, 2)
    css = (f".d{{fill:{t['ink']};opacity:0;transform-box:fill-box;transform-origin:center;animation:pop .5s ease-out forwards}}"
           "@keyframes pop{from{opacity:0;transform:scale(.2)}to{opacity:1;transform:scale(1)}}"
           ".n,.s{opacity:0;animation:up .7s ease-out forwards}.n{animation-delay:.9s}.s{animation-delay:.6s}"
           "@keyframes up{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}"
           f".r{{opacity:0;animation:cyc {life}s infinite}}"
           + "".join(f".r{i}{{animation-delay:{round(.3 + slot * i, 2)}s}}" for i in range(n))
           + f"@keyframes cyc{{0%{{opacity:0;transform:translateY(8px)}}{round(p*.12,2)}%,{round(p*.85,2)}%{{opacity:1;transform:none}}{p}%,100%{{opacity:0}}}}"
           "@media (prefers-reduced-motion:reduce){*{animation:none!important;opacity:1!important}"
           + "".join(f".r{i}{{display:none}}" for i in range(1, n)) + "}")
    body = f"<style>{css}</style>" + d
    for i, g in enumerate(PHRASES):
        body += c.text(tx, 150, g, "head", 40, t["acc"], style=f'class="r r{i}"')
    body += c.text(tx, 205, "io sono", "body", 22, t["mute"], style='class="s"')
    body += c.text(tx, 280, "Federico", "head", 72, t["ink"], style='class="n"')
    body += c.text(tx + 322, 280, "(Orso)", "head", 72, t["mute"], style='class="n"')
    body += f'<rect x="{tx}" y="318" width="64" height="3" fill="{t["acc"]}"/>'
    return c.svg(H, body)


def matrix(c):
    t = c.t
    left, cw, rh, top = 80, 150, 52, 150
    h = top + rh * len(ROWS) + 90
    b = c.text(80, 80, "Dove l'ho usato davvero", "head", 34, t["ink"])
    for j, name in enumerate(COLS):
        b += c.label(left + 300 + j * cw + cw / 2, 128, name, t["mute"], "middle")
    for i, (tool, quip, used) in enumerate(ROWS):
        y = top + i * rh
        b += f'<line x1="80" y1="{y - 12}" x2="1120" y2="{y - 12}" stroke="{t["edge"]}"/>'
        b += c.text(80, y + 14, tool, "head", 22, t["ink"])
        b += c.text(80, y + 33, quip, "body", 12, t["mute"])
        for j in range(len(COLS)):
            cx = left + 300 + j * cw + cw / 2
            b += (f'<circle cx="{cx}" cy="{y + 14}" r="9" fill="{t["acc"]}"/>' if j in used
                  else f'<circle cx="{cx}" cy="{y + 14}" r="3" fill="{t["edge"]}"/>')
    b += c.text(80, h - 30, "Pallino = c'è nel repo del progetto. Niente voti: se non l'ho usato, il pallino non c'è.", "body", 13, t["mute"])
    return c.svg(h, b)


for mode, alt in (("dark", False), ("light", True)):
    c = kit.Ctx("dirtytag", alt=alt)
    (OUT / f"hero-{mode}.svg").write_text(hero(c))
    (OUT / f"matrix-{mode}.svg").write_text(matrix(c))
print("ok")
