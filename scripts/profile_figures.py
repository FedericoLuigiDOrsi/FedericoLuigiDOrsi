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
PHRASES = ["Ciao Hermano", "Hello", "Uè", "Hola", "Bonjour", "Hallo", "Olá", "Aloha", "Merhaba", "Hej", "Witaj", "Salve"]

# (competenza, livello 3=ogni giorno 2=costruisco 1=sto imparando, nota onesta)
SKILLS = [
    ("Processi e operations", 3, "Riprogetto un flusso manuale partendo da chi lo fa, e misuro il prima e il dopo."),
    ("n8n e automazioni", 3, "Workflow in produzione su DirtyTag. So farli girare, non ancora a prova di tutto."),
    ("Airtable come database", 3, "Modelli dati, relazioni, viste. Oltre una certa scala non è il posto giusto."),
    ("Claude e gli agenti", 3, "Prompt, skill, agenti a turni con permessi stretti. Sbagliano: tutto passa da me."),
    ("Python", 2, "Script piccoli e generatori, uno scopo ciascuno. Non sono uno sviluppatore."),
    ("JavaScript, React, Next.js", 2, "Web app e animazioni, con l'AI accanto. Niente test sistematici, non sono full-stack."),
    ("Dati e stime", 2, "Misuro e dichiaro le stime come stime, come i 90 secondi per capo."),
    ("Design visivo", 1, "SVG, palette, un motivo per progetto. Ci arrivo per tentativi, non per formazione."),
]
LEVEL = {3: "ogni giorno", 2: "costruisco", 1: "sto imparando"}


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


def skills(c):
    t = c.t
    top, rh = 120, 66
    h = top + rh * len(SKILLS) + 70
    o = c.text(80, 70, "Cosa so fare, onestamente", "head", 34, t["ink"])
    for i, (name, lvl, note) in enumerate(SKILLS):
        y = top + i * rh
        o += f'<line x1="80" y1="{y - 14}" x2="1120" y2="{y - 14}" stroke="{t["edge"]}"/>'
        o += c.text(80, y + 14, name, "head", 22, t["ink"])
        o += c.text(80, y + 38, note, "body", 12.5, t["mute"])
        for k in range(3):
            fill = t["acc"] if k < lvl else "none"
            o += f'<circle cx="{830 + k * 28}" cy="{y + 8}" r="9" fill="{fill}" stroke="{t["acc"] if k < lvl else t["edge"]}" stroke-width="2"/>'
        o += c.label(1120, y + 14, LEVEL[lvl], t["mute"], "end")
    o += c.text(80, h - 28, "Autovalutazione, fatta con Claude a partire dal lavoro svolto insieme.", "body", 13, t["mute"])
    return c.svg(h, o)


BOARD = [
 ("dirtytag-automation", ["Come funziona DirtyTag, scritto", "come una tesi: dati, automazione,", "dove uso l'AI e dove no."], "n8n · Airtable · Claude", "dots"),
 ("Madeira", ["Un piano di gruppo in cui", "ognuno ritrova un suo posto,", "e un planner per i sentieri."], "React · Airtable · Vercel", "contour"),
 ("Civilia", ["Un globo dove scorri il tempo", "e compaiono i confini", "di ogni epoca."], "Next.js · three.js", "globe"),
 ("palazzo-second-brain", ["Vault Obsidian con agenti AI", "che lavorano a turni: ognuno", "ha un nome e un orario."], "Obsidian · Claude Code", "floors"),
 ("Invito di matrimonio", ["Una pagina da aprire su", "WhatsApp, più il gestionale", "della coppia."], "JavaScript · Airtable", "seal"),
]

def motif(c, kind, x, y, w, h):
    t = c.t; o = ""
    if kind == "dots":
        for i in range(int(w // 28)):
            for j in range(int(h // 28)):
                o += f'<circle cx="{x + 14 + i*28}" cy="{y + 14 + j*28}" r="2" fill="{t["edge"]}"/>'
        o += f'<circle cx="{x + w*0.62:.0f}" cy="{y + h*0.5:.0f}" r="6" fill="{t["acc"]}"><animate attributeName="r" values="6;10;6" dur="2.4s" repeatCount="indefinite"/></circle>'
    elif kind == "globe":
        cx, cy, r = x + w/2, y + h/2, min(w, h)*0.42
        o += (f'<g fill="none" stroke="{t["acc"]}" stroke-opacity=".45"><circle cx="{cx}" cy="{cy}" r="{r}"/>'
              f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*.35}"/><ellipse cx="{cx}" cy="{cy}" rx="{r*.35}" ry="{r}"/>'
              f'<ellipse cx="{cx}" cy="{cy}" rx="{r*.7}" ry="{r}"/></g><circle cx="{cx + r*.4}" cy="{cy - r*.3}" r="5" fill="{t["acc"]}"/>')
    elif kind == "contour":
        for i in range(7):
            yy = y + h - 10 - i*h/8
            o += f'<path d="M{x},{yy} C{x+w*.3},{yy-40} {x+w*.6},{yy+30} {x+w},{yy-20}" fill="none" stroke="{t["edge"]}" stroke-width="2"/>'
        o += (f'<path d="M{x+20},{y+h-20} C{x+w*.35},{y+h*.35} {x+w*.55},{y+h*.8} {x+w-20},{y+h*.2}" fill="none" stroke="{t["acc"]}" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/>'
              f'<circle cx="{x+w-20}" cy="{y+h*.2}" r="7" fill="{t["acc"]}"/>')
    elif kind == "seal":
        cx, cy = x + w/2, y + h/2
        o += (f'<path d="M{x},{y+h*.15} L{cx},{cy+10} L{x+w},{y+h*.15}" fill="none" stroke="{t["edge"]}" stroke-width="2"/>'
              f'<circle cx="{cx}" cy="{cy+10}" r="46" fill="{t["acc"]}"/><circle cx="{cx}" cy="{cy+10}" r="35" fill="none" stroke="{t["accInk"]}" stroke-opacity=".6"/>'
              + c.text(cx, cy + 27, "&", "head", 40, t["accInk"], "middle"))
    elif kind == "floors":
        for i in range(5):
            for k in range(int(w // 30)):
                lit = (k + i) % 4 == 0
                o += f'<circle cx="{x + 15 + k*30}" cy="{y + 14 + i*(h/5.4):.0f}" r="4" fill="{t["acc"] if (i==2 and k==3) else t["ink"]}" fill-opacity="{1 if (i==2 and k==3) else (0.8 if lit else 0.22)}"/>'
    return o

def tile(c, p, x, y, w, h):
    t = c.t; name, lines, stack, kind = p
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{t["radius"]}" fill="{t["card"]}" stroke="{t["edge"]}"/>'
    mh = h - 130
    o += motif(c, kind, x + 20, y + 16, w - 40, mh - 16)
    ty = y + h - 100
    o += c.text(x + 24, ty, name, "head", 24, t["ink"])
    for i, l in enumerate(lines):
        o += c.text(x + 24, ty + 26 + i*18, l, "body", 12.5, t["mute"])
    o += c.label(x + 24, y + h - 14, stack, t["acc"])
    return o


SLUG = {"dirtytag-automation": ("dirtytag", "https://github.com/FedericoLuigiDOrsi/dirtytag-automation"),
        "Madeira": ("madeira", "https://github.com/FedericoLuigiDOrsi/madeira-trip-planner-showcase"),
        "Civilia": ("civilia", "https://github.com/FedericoLuigiDOrsi/civilia-globe"),
        "palazzo-second-brain": ("palazzo", "https://github.com/FedericoLuigiDOrsi/palazzo-second-brain"),
        "Invito di matrimonio": ("matrimonio", "https://github.com/FedericoLuigiDOrsi/wedding-invitation")}
SIZES = {"dirtytag": (500, 300), "madeira": (320, 300), "civilia": (260, 300), "palazzo": (420, 300), "matrimonio": (680, 300)}
ROWS_B = [["dirtytag", "madeira", "civilia"], ["palazzo", "matrimonio"]]


def board_tiles(c, mode):
    """Una SVG per tessera, così ogni tessera si può avvolgere in un link nel README."""
    for p in BOARD:
        slug = SLUG[p[0]][0]; w, h = SIZES[slug]
        body = tile(c, p, 0.5, 0.5, w - 1, h - 1)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
               f'<style>{c.css}</style>{body}</svg>')
        (OUT / f"board-{slug}-{mode}.svg").write_text(svg)


def board_readme():
    out = []
    for row in ROWS_B:
        tot = sum(SIZES[s][0] for s in row)
        imgs = []
        for s in row:
            url = [v[1] for v in SLUG.values() if v[0] == s][0]
            name = [k for k, v in SLUG.items() if v[0] == s][0]
            pct = round(SIZES[s][0] / tot * 97, 1)
            imgs.append(f'<a href="{url}"><picture>'
                        f'<source media="(prefers-color-scheme: dark)" srcset="assets/board-{s}-dark.svg" />'
                        f'<source media="(prefers-color-scheme: light)" srcset="assets/board-{s}-light.svg" />'
                        f'<img src="assets/board-{s}-dark.svg" width="{pct}%" alt="{name}" /></picture></a>')
        out.append("<p>" + "\n".join(imgs) + "</p>")
    return "\n\n".join(out)


for mode, alt in (("dark", False), ("light", True)):
    c = kit.Ctx("dirtytag", alt=alt)
    (OUT / f"hero-{mode}.svg").write_text(hero(c))
    (OUT / f"skills-{mode}.svg").write_text(skills(c))
    board_tiles(c, mode)
print("ok")

if os.environ.get("PRINT_BOARD_README"):
    print(board_readme())
