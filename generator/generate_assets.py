#!/usr/bin/env python3
"""
Generates every animated SVG used by README.md (black & gray theme).

Run:   python generator/generate_assets.py
Edit the CONFIG block below, run it again, commit the new files in /assets.
No dependencies, standard library only.
"""
import math
import os
import random
from xml.dom import minidom
from xml.sax.saxutils import escape

random.seed(11)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "assets"))
os.makedirs(OUT, exist_ok=True)

# ============================== CONFIG ==============================
NAME = "ItzRavan"
ROLES = [
    "Full-Stack Web Developer",
    "2D & 3D Game Developer",
    "Desktop & Mobile App Builder",
    "Backend & API Engineer",
    "Minecraft Plugin & Mod Maker",
    "Discord Bot Architect",
]
HERO_CHIPS = ["WEB", "GAMES", "APPS", "BACKEND", "MODS", "BOTS"]
ORBIT = ["WEB", "GAME", "APP", "API", "MOD", "BOT"]

# self-rated comfort level, 0-100 (edit freely)
AXES = [
    ("Websites", 85),
    ("2D Games", 70),
    ("3D Games", 65),
    ("PC Apps", 85),
    ("Mobile Apps", 70),
    ("Backend", 88),
    ("Mods & Plugins", 95),
    ("Bots & AI", 92),
]

# tech ticker, two rows (add engines / languages you use, e.g. "Unity", "Godot")
STACK_ROW_1 = ["JavaScript", "Node.js", "Java", "Express", "HTML", "CSS", "Git", "GitHub Actions"]
STACK_ROW_2 = ["PostgreSQL", "SQLite", "Supabase", "Shoukaku", "Lavalink", "Paper API", "Maven", "Discord API"]

GLANCE = [
    ("2,000+", "Discord servers", "ASTRYX bot"),
    ("6", "Minecraft modes", "HideAndSeek plugin"),
    ("8+", "Things I build", "websites to bots"),
    ("4", "Featured projects", "LexClient and more"),
]

NOW = [
    ("LexClient", "Accounts, cloud sync and Roblox-style profiles"),
    ("HideAndSeek", "Morph Hunt, Prop Hunt and one-hit rework"),
    ("ASTRYX", "AI chat, TTS and the warn system"),
]

PROJECTS = [
    dict(file="card-lexclient.svg", cat="DESKTOP APP", title="LexClient", status="ACTIVE",
         desc=["One launcher for Roblox and Minecraft:",
               "mods, accounts, friends, rich Discord",
               "status and safe auto-updates."],
         pills=["Desktop", "Roblox", "Discord", "Supabase"], foot="Windows 10 | 11", art="launcher"),
    dict(file="card-astryx.svg", cat="DISCORD BOT", title="ASTRYX", status="LIVE",
         desc=["Multipurpose Discord bot: music, AI",
               "chat, warns and TTS, running in",
               "2,000+ servers."],
         pills=["Node.js", "Shoukaku", "Lavalink", "PostgreSQL"], foot="2,000+ servers", art="equalizer"),
    dict(file="card-hideandseek.svg", cat="MINECRAFT PLUGIN", title="HideAndSeek", status="ACTIVE",
         desc=["Paper plugin with Classic, Prop Hunt,",
               "Infector, Frozen, Tiny and Morph Hunt",
               "modes, shops and custom maps."],
         pills=["Java", "Paper API", "Maven", "6 modes"], foot="6 game modes", art="grid"),
    dict(file="card-hori.svg", cat="AI CHATBOT", title="HORI", status="IN DEVELOPMENT",
         desc=["An AI friend that chats in DMs. Built",
               "for Discord, coming to Instagram via",
               "the official Meta API."],
         pills=["Node.js", "Express", "Webhooks", "Meta API"], foot="Discord / Instagram", art="chat"),
]
# ====================================================================

BG = "#07070a"
PANEL = "#0d0d11"
PANEL2 = "#15151b"
LINE = "#26262e"
LINE2 = "#34343d"
T0 = "#ffffff"
T1 = "#d4d4db"
T2 = "#9a9aa6"
T3 = "#6a6a76"
SANS = "Segoe UI,Inter,Helvetica,Arial,sans-serif"
MONO = "Fira Code,JetBrains Mono,Consolas,Menlo,monospace"

SIL = ('<linearGradient id="sil" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/>'
       '<stop offset=".55" stop-color="#bdbdc8"/><stop offset="1" stop-color="#7c7c88"/></linearGradient>')
GLOW = ('<filter id="gl" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="3" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
SHEEN = ('<linearGradient id="sheen" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
         '<stop offset=".5" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>')


def svg(w, h, defs, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">\n'
            f'<defs>{defs}</defs>\n{body}\n</svg>\n')


def save(name, content):
    minidom.parseString(content.encode("utf-8"))  # raises if the XML is broken
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", name, f"({len(content) // 1024 or 1} KB)")


def kt(values):
    return ";".join(f"{v:.4f}".rstrip("0").rstrip(".") if v not in (0, 1) else str(int(v)) for v in values)


def animate(attr, values, dur, begin=0, **kw):
    extra = " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in kw.items())
    return (f'<animate attributeName="{attr}" values="{values}" dur="{dur}s" begin="{begin}s" '
            f'repeatCount="indefinite" {extra}/>')


# ------------------------------------------------------------------ HERO
def hero():
    W, H = 1600, 560
    cx, cy = 1230, 280
    name_w = len(NAME) * 88
    defs = SIL + GLOW + f'''
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0e0e12"/><stop offset="1" stop-color="#050507"/></linearGradient>
<radialGradient id="rg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffffff" stop-opacity=".20"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity=".07"/></pattern>
<radialGradient id="fadeG" cx="50%" cy="50%" r="70%"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>
<mask id="fade"><rect width="{W}" height="{H}" fill="url(#fadeG)"/></mask>
<linearGradient id="sw" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".85"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="lineG" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="round"><rect width="{W}" height="{H}" rx="36"/></clipPath>
<clipPath id="nameclip"><text x="90" y="300" font-size="150" font-weight="900" font-family="{SANS}" textLength="{name_w}" lengthAdjust="spacingAndGlyphs">{escape(NAME)}</text></clipPath>
'''
    b = [f'<g clip-path="url(#round)"><rect width="{W}" height="{H}" fill="url(#bg)"/>']
    # moving grid
    b.append(f'<g mask="url(#fade)"><g><animateTransform attributeName="transform" type="translate" values="0 0;40 40" dur="5s" repeatCount="indefinite"/>'
             f'<rect x="-40" y="-40" width="{W + 80}" height="{H + 80}" fill="url(#grid)"/></g></g>')
    # glows
    b.append(f'<circle cx="{cx}" cy="{cy}" r="300" fill="url(#rg)">{animate("r", "270;330;270", 5)}{animate("opacity", ".6;1;.6", 5)}</circle>')
    b.append(f'<circle cx="160" cy="560" r="260" fill="url(#rg)" opacity=".5">{animate("opacity", ".3;.6;.3", 6)}</circle>')
    # particles
    for _ in range(30):
        x = random.randint(20, W - 20)
        r = random.choice([1, 1.4, 1.8, 2.4])
        dur = round(random.uniform(6, 13), 1)
        beg = round(random.uniform(0, 8), 1)
        b.append(f'<circle cx="{x}" cy="580" r="{r}" fill="#fff" opacity="0">'
                 f'<animate attributeName="cy" from="580" to="-20" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="0;.7;.7;0" keyTimes="0;.15;.8;1" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/></circle>')
    # orbit graphic
    o = [f'<g transform="translate({cx} {cy})">']
    o.append(f'<g><animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="90s" repeatCount="indefinite"/>'
             f'<circle r="246" fill="none" stroke="#fff" stroke-opacity=".14" stroke-dasharray="3 10"/></g>')
    o.append('<circle r="190" fill="none" stroke="#fff" stroke-opacity=".16"/>')
    o.append('<circle r="130" fill="none" stroke="#fff" stroke-opacity=".10"/>')
    nodes = ['<g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="48s" repeatCount="indefinite"/>']
    for i, lab in enumerate(ORBIT):
        a = math.radians(i * 360 / len(ORBIT))
        x, y = 190 * math.cos(a), 190 * math.sin(a)
        nodes.append(f'<g transform="translate({x:.1f} {y:.1f})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="-360" dur="48s" repeatCount="indefinite"/>'
                     f'<rect x="-42" y="-16" width="84" height="32" rx="16" fill="{PANEL}" stroke="{T1}" stroke-opacity=".6"/>'
                     f'<text y="5" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" fill="#fff" letter-spacing="1.5">{lab}</text></g></g>')
    nodes.append('</g>')
    o.append("".join(nodes))
    dots = ['<g><animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="30s" repeatCount="indefinite"/>']
    for i in range(3):
        a = math.radians(i * 120 + 30)
        dots.append(f'<circle cx="{130 * math.cos(a):.1f}" cy="{130 * math.sin(a):.1f}" r="6" fill="#fff" opacity=".8"/>')
    dots.append('</g>')
    o.append("".join(dots))
    o.append(f'<circle r="54" fill="none" stroke="#fff"><animate attributeName="r" values="54;86" dur="2.6s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values=".5;0" dur="2.6s" repeatCount="indefinite"/></circle>')
    o.append(f'<circle r="54" fill="{PANEL}" stroke="{T1}" stroke-width="2"/>')
    o.append(f'<text y="14" text-anchor="middle" font-family="{MONO}" font-size="40" font-weight="800" fill="#fff" filter="url(#gl)">&lt;/&gt;</text>')
    o.append('</g>')
    b.append("".join(o))
    # left text
    b.append(f'<text x="96" y="150" font-family="{MONO}" font-size="24" fill="{T3}">&lt;hello world /&gt;  I am</text>')
    b.append(f'<text x="90" y="300" font-size="150" font-weight="900" font-family="{SANS}" fill="url(#sil)" textLength="{name_w}" lengthAdjust="spacingAndGlyphs">{escape(NAME)}</text>')
    b.append(f'<g clip-path="url(#nameclip)"><rect x="-300" y="150" width="240" height="170" fill="url(#sw)" transform="skewX(-20)">'
             f'<animate attributeName="x" values="0;1300;1300" keyTimes="0;.45;1" dur="5s" begin="1s" repeatCount="indefinite"/></rect></g>')
    b.append(f'<text x="96" y="352" font-family="{SANS}" font-size="26" font-weight="600" letter-spacing="9" fill="{T2}">MULTI-DISCIPLINE DEVELOPER</text>')
    # typewriter
    T, C, x0 = 3.4, 3.4 * len(ROLES), 140
    b.append(f'<text x="96" y="420" font-family="{MONO}" font-size="44" font-weight="700" fill="{T3}">&gt;</text>')
    for i, role in enumerate(ROLES):
        w = round(len(role) * 26.4, 1)
        s = i * T
        pts = [(s, 0), (s + 1.3, w), (s + T - 0.7, w), (s + T - 0.25, 0)]
        times = [p[0] / C for p in pts]
        vals = [p[1] for p in pts]
        if i > 0:
            times = [0] + times
            vals = [0] + vals
        times = times + [1]
        vals = vals + [0]
        wv = ";".join(str(v) for v in vals)
        xv = ";".join(str(round(x0 + v, 1)) for v in vals)
        base = w if i == 0 else 0
        b.append(f'<clipPath id="rc{i}"><rect x="{x0}" y="374" width="{base}" height="60">'
                 f'<animate attributeName="width" values="{wv}" keyTimes="{kt(times)}" dur="{C}s" repeatCount="indefinite"/></rect></clipPath>')
        b.append(f'<text clip-path="url(#rc{i})" x="{x0}" y="420" font-family="{MONO}" font-size="44" font-weight="700" fill="#fff" '
                 f'textLength="{w}" lengthAdjust="spacingAndGlyphs">{escape(role)}</text>')
        ot = [0, (s + T - 0.25) / C, 1] if i == 0 else [0, s / C, (s + T - 0.25) / C, 1]
        ov = "1;0;0" if i == 0 else "0;1;0;0"
        b.append(f'<rect y="382" width="4" height="46" fill="#fff" x="{x0}" opacity="{1 if i == 0 else 0}">'
                 f'<animate attributeName="x" values="{xv}" keyTimes="{kt(times)}" dur="{C}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="{ov}" keyTimes="{kt(ot)}" calcMode="discrete" dur="{C}s" repeatCount="indefinite"/></rect>')
    # chips
    x = 96
    for i, c in enumerate(HERO_CHIPS):
        w = len(c) * 13 + 44
        b.append(f'<g><rect x="{x}" y="470" width="{w}" height="42" rx="21" fill="#fff" fill-opacity=".05" stroke="#fff" stroke-opacity=".5">'
                 f'{animate("stroke-opacity", ".2;.8;.2", 3, i * 0.4)}</rect>'
                 f'<text x="{x + w / 2}" y="497" text-anchor="middle" font-family="{MONO}" font-size="17" font-weight="700" fill="#fff" letter-spacing="2">{c}</text></g>')
        x += w + 14
    b.append(f'<rect y="554" width="{W}" height="6" fill="url(#lineG)">{animate("opacity", ".3;1;.3", 3)}</rect></g>')
    b.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="35" fill="none" stroke="#fff" stroke-opacity=".16" stroke-width="2"/>')
    save("hero.svg", svg(W, H, defs, "\n".join(b)))


# --------------------------------------------------------------- HEADERS
def header(file, num, title, sub):
    W, H = 1000, 110
    tw = len(title) * 24 + 10
    defs = GLOW + SHEEN + f'''
<linearGradient id="bg" x1="0" x2="1"><stop offset="0" stop-color="#15151b"/><stop offset="1" stop-color="#07070a"/></linearGradient>
<pattern id="st" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="1.4" height="10" fill="#fff" fill-opacity=".07"/></pattern>
<linearGradient id="mf" x1="0" x2="1"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient>
<mask id="m"><rect x="560" width="440" height="{H}" fill="url(#mf)"/></mask>
<linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#6a6a76"/></linearGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath>
'''
    b = [f'<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#bg)"/>',
         f'<rect x="560" width="440" height="{H}" fill="url(#st)" mask="url(#m)"/>',
         f'<rect x="-260" width="260" height="{H}" fill="url(#sheen)">{animate("x", "-260;1000;1000", 6, 0, keyTimes="0;.6;1")}</rect>',
         f'<rect width="6" height="{H}" fill="url(#bar)">{animate("opacity", "1;.4;1", 2.4)}</rect>',
         f'<text x="34" y="78" font-family="{MONO}" font-size="60" font-weight="800" fill="none" stroke="#fff" stroke-opacity=".3" stroke-width="1.3">{num}</text>',
         f'<text x="140" y="56" font-family="{SANS}" font-size="32" font-weight="800" letter-spacing="5" fill="#fff" filter="url(#gl)">{escape(title)}</text>',
         f'<text x="140" y="84" font-family="{SANS}" font-size="15" fill="{T2}">{escape(sub)}</text>',
         f'<rect x="140" y="95" width="{tw}" height="2" rx="1" fill="#fff">'
         f'<animate attributeName="width" values="0;{tw};{tw};0" keyTimes="0;.3;.8;1" dur="5s" repeatCount="indefinite"/></rect>']
    for i in range(7):
        h0 = random.choice([14, 18, 22])
        hs = [h0, random.randint(34, 58), random.randint(18, 40), random.randint(40, 62), h0]
        ys = [76 - v for v in hs]
        d = round(random.uniform(0.9, 1.6), 2)
        b.append(f'<rect x="{846 + i * 17}" y="{ys[0]}" width="7" height="{hs[0]}" rx="3" fill="#fff" fill-opacity=".85">'
                 f'{animate("height", ";".join(map(str, hs)), d, i * 0.12)}{animate("y", ";".join(map(str, ys)), d, i * 0.12)}</rect>')
    b.append('</g>')
    b.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="#fff" stroke-opacity=".16"/>')
    save(file, svg(W, H, defs, "\n".join(b)))


def divider():
    defs = ('<linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/>'
            '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            '<radialGradient id="d"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="#d4d4db"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>')
    body = ('<rect y="6" width="1000" height="2" fill="url(#g)"/>'
            '<circle cy="7" r="7" fill="url(#d)"><animate attributeName="cx" values="0;1000;0" dur="7s" repeatCount="indefinite"/></circle>')
    save("divider.svg", svg(1000, 14, defs, body))


# ---------------------------------------------------------------- GLANCE
def glance():
    W, H = 1000, 170
    defs = SIL + '<linearGradient id="cg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#16161c"/><stop offset="1" stop-color="#0a0a0d"/></linearGradient>'
    b = []
    for i, (val, label, sub) in enumerate(GLANCE):
        x = 18 + i * 246
        b.append(f'<g transform="translate({x} 20)">'
                 f'<rect width="232" height="130" rx="16" fill="url(#cg)" stroke="{LINE}"/>'
                 f'<rect x="1" y="1" width="3" height="128" rx="1.5" fill="#fff" fill-opacity=".7">{animate("opacity", "1;.3;1", 3, i * 0.4)}</rect>'
                 f'<g transform="translate(46 56)"><circle r="22" fill="none" stroke="{LINE2}" stroke-width="3"/>'
                 f'<g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="{4 + i}s" repeatCount="indefinite"/>'
                 f'<circle r="22" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-dasharray="38 100"/></g>'
                 f'<circle r="5" fill="#fff">{animate("r", "4;6;4", 2, i * 0.3)}</circle></g>'
                 f'<text x="86" y="64" font-family="{SANS}" font-size="34" font-weight="800" fill="#fff">{escape(val)}</text>'
                 f'<text x="86" y="88" font-family="{SANS}" font-size="13" font-weight="600" fill="{T1}">{escape(label)}</text>'
                 f'<text x="86" y="108" font-family="{MONO}" font-size="11" fill="{T3}">{escape(sub)}</text></g>')
    save("glance.svg", svg(W, H, defs, "\n".join(b)))


# -------------------------------------------------------------- TERMINAL
def terminal():
    W, H = 1000, 306
    cw, fs, C = 10.2, 17, 15.0
    lines = [  # (prompt, text, colour, start second)
        ("$ ", "whoami", "#ffffff", 0.4),
        ("", f"{NAME} - multi-discipline developer", T1, 1.8),
        ("$ ", "ls ~/what-i-build", "#ffffff", 3.4),
        ("", "websites/  games-2d/  games-3d/  apps/  backend/  mods/  bots/", T1, 5.0),
        ("$ ", "cat now.txt", "#ffffff", 7.6),
        ("", "shipping updates, one commit at a time", T1, 9.0),
    ]
    defs = ('<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#101015"/><stop offset="1" stop-color="#07070a"/></linearGradient>'
            '<clipPath id="c"><rect width="1000" height="306" rx="16"/></clipPath>')
    b = [f'<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#bg)"/>',
         f'<rect width="{W}" height="42" fill="#17171d"/><line y1="42" x2="{W}" y2="42" stroke="{LINE}"/>']
    for i, col in enumerate(["#4a4a54", "#4a4a54", "#4a4a54"]):
        b.append(f'<circle cx="{26 + i * 22}" cy="21" r="6" fill="{col}">{animate("fill", "#4a4a54;#bdbdc8;#4a4a54", 4.5, i * 0.5)}</circle>')
    b.append(f'<text x="500" y="26" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{T3}">~/{escape(NAME.lower())} - zsh</text>')
    for i, (pre, txt, col, s) in enumerate(lines):
        y = 96 + i * 34
        n = len(pre) + len(txt)
        w = round(n * cw, 1)
        d = min(0.9, 0.05 * n + 0.2)
        times = [0, s / C, (s + d) / C, 0.93, 0.94, 1]
        wv = f"0;0;{w};{w};0;0"
        xv = f"40;40;{40 + w};{40 + w};40;40"
        b.append(f'<clipPath id="l{i}"><rect x="40" y="{y - 20}" width="{w}" height="28">'
                 f'<animate attributeName="width" values="{wv}" keyTimes="{kt(times)}" dur="{C}s" repeatCount="indefinite"/></rect></clipPath>')
        g = f'<g clip-path="url(#l{i})">'
        if pre:
            g += f'<text x="40" y="{y}" font-family="{MONO}" font-size="{fs}" fill="{T3}" textLength="{round(len(pre) * cw, 1)}">{escape(pre)}</text>'
        g += (f'<text x="{40 + len(pre) * cw:.1f}" y="{y}" font-family="{MONO}" font-size="{fs}" fill="{col}" xml:space="preserve" '
              f'textLength="{round(len(txt) * cw, 1)}" lengthAdjust="spacingAndGlyphs">{escape(txt)}</text></g>')
        b.append(g)
        last = i == len(lines) - 1
        ot = [0, s / C, (s + d) / C, 1] if not last else [0, s / C, 0.93, 1]
        ov = "0;1;0;0"
        b.append(f'<rect y="{y - 15}" width="9" height="19" fill="#fff" x="40" opacity="0">'
                 f'<animate attributeName="x" values="{xv}" keyTimes="{kt(times)}" dur="{C}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="{ov}" keyTimes="{kt(ot)}" calcMode="discrete" dur="{C}s" repeatCount="indefinite"/></rect>')
    b.append('</g>')
    b.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="#fff" stroke-opacity=".16"/>')
    save("terminal.svg", svg(W, H, defs, "\n".join(b)))


# ------------------------------------------------------------------- NOW
def now():
    W, H = 1000, 230
    defs = ('<linearGradient id="bg" x1="0" x2="1"><stop offset="0" stop-color="#101015"/><stop offset="1" stop-color="#07070a"/></linearGradient>'
            '<clipPath id="c"><rect width="1000" height="230" rx="16"/></clipPath>'
            '<clipPath id="trk"><rect x="640" y="0" width="320" height="8" rx="4"/></clipPath>')
    b = [f'<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#bg)"/>',
         f'<text x="34" y="44" font-family="{MONO}" font-size="14" letter-spacing="4" fill="{T2}">CURRENTLY BUILDING</text>',
         f'<line x1="34" y1="58" x2="966" y2="58" stroke="{LINE}"/>']
    for i, (name, desc) in enumerate(NOW):
        y = 98 + i * 54
        stripes = "".join(f'<polygon points="{640 + k * 24},8 {640 + k * 24 + 12},8 {640 + k * 24 + 20},0 {640 + k * 24 + 8},0" fill="#fff" fill-opacity=".85"/>' for k in range(-1, 15))
        b.append(f'<g transform="translate(0 {y})"><circle cx="42" cy="0" r="5" fill="#fff"><animate attributeName="opacity" values="1;.25;1" dur="1.6s" begin="{i * 0.3}s" repeatCount="indefinite"/></circle>'
                 f'<circle cx="42" cy="0" r="5" fill="none" stroke="#fff"><animate attributeName="r" values="5;14" dur="1.6s" begin="{i * 0.3}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values=".6;0" dur="1.6s" begin="{i * 0.3}s" repeatCount="indefinite"/></circle>'
                 f'<text x="66" y="6" font-family="{SANS}" font-size="19" font-weight="800" fill="#fff">{escape(name)}</text>'
                 f'<text x="230" y="6" font-family="{SANS}" font-size="14" fill="{T2}">{escape(desc)}</text>'
                 f'<g transform="translate(0 -4)"><rect x="640" width="320" height="8" rx="4" fill="#1a1a21"/>'
                 f'<g clip-path="url(#trk)"><g><animateTransform attributeName="transform" type="translate" values="0 0;24 0" dur="1.2s" repeatCount="indefinite"/>'
                 f'<g opacity=".55">{stripes}</g></g></g></g></g>')
    b.append('</g>')
    b.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="#fff" stroke-opacity=".16"/>')
    save("now.svg", svg(W, H, defs, "\n".join(b)))


# ---------------------------------------------------------- CAPABILITIES
def icon_web():
    s = ['<rect x="2" y="8" width="52" height="40" rx="6"/><line x1="2" y1="20" x2="54" y2="20"/>',
         '<circle cx="9" cy="14" r="1.6" fill="#d4d4db"/><circle cx="15" cy="14" r="1.6" fill="#d4d4db"/><circle cx="21" cy="14" r="1.6" fill="#d4d4db"/>']
    for i, y in enumerate([29, 36, 43]):
        s.append(f'<line x1="10" y1="{y}" x2="40" y2="{y}"><animate attributeName="x2" values="10;{36 + i * 6};{36 + i * 6};10" keyTimes="0;.4;.85;1" dur="4s" begin="{i * 0.3}s" repeatCount="indefinite"/></line>')
    return "".join(s)


def icon_games():
    return ('<rect x="2" y="14" width="52" height="30" rx="15"/><line x1="13" y1="29" x2="25" y2="29"/><line x1="19" y1="23" x2="19" y2="35"/>'
            f'<circle cx="38" cy="25" r="3.2" fill="#d4d4db">{animate("r", "3.2;4.6;3.2", 1.6)}</circle>'
            f'<circle cx="45" cy="32" r="3.2" fill="#d4d4db">{animate("r", "3.2;4.6;3.2", 1.6, 0.8)}</circle>')


def icon_apps():
    return ('<rect x="2" y="8" width="38" height="28" rx="4"/><line x1="21" y1="36" x2="21" y2="45"/><line x1="12" y1="45" x2="30" y2="45"/>'
            f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="2.6s" repeatCount="indefinite"/>'
            f'<rect x="34" y="20" width="20" height="32" rx="5" fill="{PANEL2}"/><line x1="40" y1="46" x2="48" y2="46"/></g>')


def icon_backend():
    s = []
    for i in range(3):
        y = 6 + i * 16
        s.append(f'<rect x="4" y="{y}" width="48" height="12" rx="3"/><circle cx="12" cy="{y + 6}" r="2" fill="#d4d4db">'
                 f'{animate("opacity", "1;.2;1", 1.4 + i * 0.3, i * 0.25)}</circle><line x1="26" y1="{y + 6}" x2="44" y2="{y + 6}"/>')
    return "".join(s)


def icon_mods():
    return ('<polygon points="28,4 50,16 28,28 6,16"/><polygon points="6,16 28,28 28,52 6,40"/><polygon points="50,16 28,28 28,52 50,40"/>'
            f'<circle cx="28" cy="16" r="2.4" fill="#d4d4db">{animate("opacity", "1;.2;1", 1.8)}</circle>')


def icon_bots():
    return ('<rect x="8" y="16" width="40" height="30" rx="9"/><line x1="28" y1="16" x2="28" y2="9"/>'
            f'<circle cx="28" cy="6" r="3" fill="#d4d4db">{animate("opacity", "1;.2;1", 1.5)}</circle>'
            '<rect x="2" y="26" width="5" height="10" rx="2"/><rect x="49" y="26" width="5" height="10" rx="2"/>'
            '<ellipse cx="20" cy="30" rx="4" ry="4" fill="#d4d4db"><animate attributeName="ry" values="4;4;.6;4" keyTimes="0;.88;.93;1" dur="4s" repeatCount="indefinite"/></ellipse>'
            '<ellipse cx="36" cy="30" rx="4" ry="4" fill="#d4d4db"><animate attributeName="ry" values="4;4;.6;4" keyTimes="0;.88;.93;1" dur="4s" repeatCount="indefinite"/></ellipse>'
            '<line x1="21" y1="39" x2="35" y2="39"/>')


CAPS = [
    ("WEBSITES", "frontend to full-stack", icon_web, ["Landing pages and portfolios", "Dashboards and web apps", "REST APIs with databases"]),
    ("GAMES 2D / 3D", "playable worlds", icon_games, ["2D and 3D game prototypes", "Gameplay systems and mechanics", "Multiplayer and game logic"]),
    ("APPS", "desktop and mobile", icon_apps, ["PC apps and launchers", "Mobile apps", "Installers and auto-update"]),
    ("BACKEND", "servers that hold up", icon_backend, ["APIs, webhooks, realtime", "SQL databases and routing", "Auth and cloud sync"]),
    ("MODS & PLUGINS", "extend any game", icon_mods, ["Minecraft Paper plugins", "Game scripts and mods", "Custom modes and systems"]),
    ("BOTS & AI", "automation with a brain", icon_bots, ["Discord music and mod bots", "AI chat personas", "Telegram and Instagram bots"]),
]


def capabilities():
    W, H = 1000, 460
    defs = SHEEN + '<linearGradient id="cg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#16161c"/><stop offset="1" stop-color="#0a0a0d"/></linearGradient>'
    b = []
    for i, (title, tag, icon, bullets) in enumerate(CAPS):
        col, row = i % 3, i // 3
        x, y = 30 + col * 320, 20 + row * 220
        defs += f'<clipPath id="k{i}"><rect width="300" height="200" rx="16"/></clipPath>'
        g = [f'<g transform="translate({x} {y})"><g clip-path="url(#k{i})"><rect width="300" height="200" fill="url(#cg)"/>',
             f'<rect x="-140" y="0" width="140" height="2" fill="#fff" fill-opacity=".8">{animate("x", "-140;300;300", 4.5, i * 0.7, keyTimes="0;.5;1")}</rect>',
             f'<rect x="20" y="20" width="64" height="64" rx="14" fill="#101015" stroke="{LINE2}"/>',
             f'<g transform="translate(24 24)" stroke="{T1}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">{icon()}</g>',
             f'<text x="100" y="48" font-family="{SANS}" font-size="20" font-weight="800" letter-spacing="1" fill="#fff">{escape(title)}</text>',
             f'<text x="100" y="70" font-family="{MONO}" font-size="12" fill="{T3}">{escape(tag)}</text>',
             f'<line x1="20" y1="102" x2="280" y2="102" stroke="{LINE}"/>']
        for k, t in enumerate(bullets):
            yy = 130 + k * 24
            g.append(f'<rect x="22" y="{yy - 7}" width="5" height="5" fill="#fff" fill-opacity=".8">{animate("opacity", "1;.3;1", 2.4, k * 0.4 + i * 0.1)}</rect>'
                     f'<text x="38" y="{yy}" font-family="{SANS}" font-size="14" fill="#b4b4be">{escape(t)}</text>')
        g.append(f'</g><rect x=".5" y=".5" width="299" height="199" rx="16" fill="none" stroke="#fff" stroke-opacity=".14"/></g>')
        b.append("".join(g))
    save("capabilities.svg", svg(W, H, defs, "\n".join(b)))


# ------------------------------------------------------------ RADAR/BARS
def panel_head(title, right):
    return (f'<text x="22" y="34" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{T2}">{title}</text>'
            f'<text x="478" y="34" text-anchor="end" font-family="{MONO}" font-size="11" fill="{T3}">{right}</text>'
            f'<line x1="22" y1="48" x2="478" y2="48" stroke="{LINE}"/>')


def radar():
    W, H = 500, 440
    cx, cy, R = 250, 250, 122
    n = len(AXES)
    ang = lambda i: -math.pi / 2 + 2 * math.pi * i / n
    P = lambda i, r: (r * math.cos(ang(i)), r * math.sin(ang(i)))
    defs = ('<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#101015"/><stop offset="1" stop-color="#07070a"/></linearGradient>'
            '<clipPath id="c"><rect width="500" height="440" rx="18"/></clipPath>')
    b = [f'<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#bg)"/>', panel_head("SKILL RADAR", "self-rated"), f'<g transform="translate({cx} {cy})">']
    for k in range(1, 5):
        pts = " ".join("{:.1f},{:.1f}".format(*P(i, R * k / 4)) for i in range(n))
        b.append(f'<polygon points="{pts}" fill="none" stroke="#fff" stroke-opacity="{.07 + k * .02:.2f}"/>')
    for i in range(n):
        x, y = P(i, R)
        b.append(f'<line x2="{x:.1f}" y2="{y:.1f}" stroke="#fff" stroke-opacity=".08"/>')
    # sweep
    a2 = math.radians(-38)
    b.append(f'<g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="8s" repeatCount="indefinite"/>'
             f'<path d="M0 0 L{R} 0 A{R} {R} 0 0 0 {R * math.cos(a2):.1f} {R * math.sin(a2):.1f} Z" fill="#fff" fill-opacity=".07"/>'
             f'<line x2="{R}" stroke="#fff" stroke-opacity=".5"/></g>')
    dp = [P(i, R * v / 100) for i, (_, v) in enumerate(AXES)]
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in dp)
    inner = [f'<polygon points="{pts}" fill="#fff" fill-opacity=".13" stroke="#fff" stroke-width="2" stroke-linejoin="round"/>']
    for x, y in dp:
        inner.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#fff">{animate("r", "3;5.5;3", 2.2)}</circle>')
    b.append('<g><animateTransform attributeName="transform" type="scale" values="0;1;1" keyTimes="0;.15;1" calcMode="spline" '
             'keySplines=".2 .8 .2 1;0 0 1 1" dur="10s" repeatCount="indefinite"/>' + "".join(inner) + '</g>')
    for i, (lab, v) in enumerate(AXES):
        x, y = P(i, R + 22)
        anchor = "middle" if abs(x) < 6 else ("start" if x > 0 else "end")
        b.append(f'<text x="{x:.1f}" y="{y + 4:.1f}" text-anchor="{anchor}" font-family="{SANS}" font-size="13" font-weight="600" fill="{T1}">{escape(lab)}</text>')
    b.append('</g></g>')
    b.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="#fff" stroke-opacity=".16"/>')
    save("skills-radar.svg", svg(W, H, defs, "\n".join(b)))


def bars():
    W, H = 500, 440
    defs = ('<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#101015"/><stop offset="1" stop-color="#07070a"/></linearGradient>'
            '<linearGradient id="fill" x1="0" x2="1"><stop offset="0" stop-color="#6a6a76"/><stop offset="1" stop-color="#ffffff"/></linearGradient>'
            '<clipPath id="c"><rect width="500" height="440" rx="18"/></clipPath>')
    b = [f'<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#bg)"/>', panel_head("COMFORT LEVEL", "0 - 100")]
    for i, (lab, v) in enumerate(AXES):
        y = 92 + i * 41
        w = round(250 * v / 100, 1)
        bd = i * 0.12
        b.append(f'<text x="22" y="{y + 5}" font-family="{MONO}" font-size="13" fill="{T1}">{escape(lab)}</text>'
                 f'<rect x="170" y="{y - 5}" width="250" height="10" rx="5" fill="#1a1a21"/>'
                 f'<rect x="170" y="{y - 5}" width="{w}" height="10" rx="5" fill="url(#fill)">'
                 f'<animate attributeName="width" values="0;{w};{w}" keyTimes="0;.15;1" dur="10s" begin="{bd}s" repeatCount="indefinite"/></rect>'
                 f'<circle cx="{170 + w}" cy="{y}" r="6" fill="#fff"><animate attributeName="cx" values="170;{170 + w};{170 + w}" keyTimes="0;.15;1" dur="10s" begin="{bd}s" repeatCount="indefinite"/>'
                 f'{animate("opacity", ".6;1;.6", 1.8, bd)}</circle>'
                 f'<text x="478" y="{y + 5}" text-anchor="end" font-family="{MONO}" font-size="13" font-weight="700" fill="#fff">{v}%</text>')
    b.append('</g>')
    b.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="#fff" stroke-opacity=".16"/>')
    save("skills-bars.svg", svg(W, H, defs, "\n".join(b)))


# -------------------------------------------------------- PROJECT CARDS
def art_launcher():
    s = [f'<rect width="128" height="100" rx="10" fill="#101015" stroke="{LINE2}"/>']
    for i in range(3):
        s.append(f'<circle cx="{10 + i * 8}" cy="9" r="2.4" fill="#3a3a44"/>')
    s.append('<rect x="8" y="22" width="22" height="70" rx="5" fill="#17171d"/>')
    for i in range(4):
        s.append(f'<rect x="13" y="{30 + i * 10}" width="12" height="3" rx="1.5" fill="#2e2e38"/>')
    for i in range(3):
        x = 38 + i * 28
        s.append(f'<rect x="{x}" y="24" width="24" height="24" rx="5" fill="#17171d" stroke="{LINE2}"/>')
        vals = ["0", "0", "0"]
        vals[i] = "1"
        s.append(f'<rect x="{x}" y="24" width="24" height="24" rx="5" fill="#fff" fill-opacity=".14" stroke="#fff" opacity="0">'
                 f'<animate attributeName="opacity" values="{";".join(vals)}" calcMode="discrete" dur="4.5s" repeatCount="indefinite"/></rect>')
    s.append('<rect x="38" y="62" width="80" height="7" rx="3.5" fill="#17171d"/>'
             '<rect x="38" y="62" width="80" height="7" rx="3.5" fill="#fff"><animate attributeName="width" values="0;80;80" keyTimes="0;.7;1" dur="4.5s" repeatCount="indefinite"/></rect>'
             '<rect x="38" y="78" width="62" height="3" rx="1.5" fill="#2e2e38"/><rect x="38" y="86" width="40" height="3" rx="1.5" fill="#2e2e38"/>')
    return "".join(s)


def art_equalizer():
    s = []
    for i in range(11):
        hs = [random.randint(14, 30), random.randint(50, 92), random.randint(24, 60), random.randint(40, 84), 0]
        hs[4] = hs[0]
        ys = [96 - h for h in hs]
        d = round(random.uniform(0.9, 1.7), 2)
        s.append(f'<rect x="{4 + i * 11.5:.1f}" y="{ys[0]}" width="8" height="{hs[0]}" rx="3" fill="url(#sil)">'
                 f'{animate("height", ";".join(map(str, hs)), d, i * 0.1)}{animate("y", ";".join(map(str, ys)), d, i * 0.1)}</rect>')
    return "".join(s)


def art_grid():
    s = []
    for r in range(3):
        for c in range(4):
            s.append(f'<rect x="{4 + c * 31}" y="{6 + r * 30}" width="26" height="22" rx="5" fill="#15151b" stroke="{LINE2}"/>')
    seq = [(0, 0), (2, 1), (1, 2), (3, 0), (0, 2), (3, 2), (1, 0)]
    vals = ";".join(f"{4 + c * 31 + 13} {6 + r * 30 + 11}" for c, r in seq)
    s.append(f'<g><animateTransform attributeName="transform" type="translate" values="{vals}" calcMode="discrete" dur="8.4s" repeatCount="indefinite"/>'
             f'<circle r="15" fill="#fff" fill-opacity=".08" stroke="#fff" stroke-width="2"/><circle r="15" fill="none" stroke="#fff">'
             f'<animate attributeName="r" values="12;22" dur="1.2s" repeatCount="indefinite"/><animate attributeName="opacity" values=".7;0" dur="1.2s" repeatCount="indefinite"/></circle>'
             f'<circle r="2.5" fill="#fff"/></g>')
    return "".join(s)


def art_chat():
    d = lambda k: f'<animate attributeName="opacity" values="1;.2;1" dur="1.2s" begin="{k * 0.2}s" repeatCount="indefinite"/>'
    return (f'<rect x="0" y="2" width="84" height="28" rx="12" fill="#1a1a21" stroke="{LINE2}"/>'
            f'<circle cx="22" cy="16" r="3" fill="{T2}">{d(0)}</circle><circle cx="34" cy="16" r="3" fill="{T2}">{d(1)}</circle><circle cx="46" cy="16" r="3" fill="{T2}">{d(2)}</circle>'
            '<rect x="44" y="40" width="84" height="26" rx="12" fill="#d4d4db"/>'
            f'<rect x="55" y="49" width="52" height="3" rx="1.5" fill="{PANEL}" opacity=".75"/><rect x="55" y="56" width="32" height="3" rx="1.5" fill="{PANEL}" opacity=".75"/>'
            f'<rect x="0" y="74" width="64" height="24" rx="11" fill="#1a1a21" stroke="{LINE2}"/>'
            f'<rect x="10" y="84" width="40" height="3" rx="1.5" fill="{T3}"><animate attributeName="width" values="0;40;40" keyTimes="0;.6;1" dur="3.5s" repeatCount="indefinite"/></rect>')


ARTS = dict(launcher=art_launcher, equalizer=art_equalizer, grid=art_grid, chat=art_chat)


def card(p):
    W, H = 500, 290
    defs = SIL + '<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#16161c"/><stop offset="1" stop-color="#08080b"/></linearGradient>' + SHEEN
    defs += (f'<clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath>'
             '<pattern id="dots" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#fff" fill-opacity=".08"/></pattern>'
             '<linearGradient id="mf" x1="0" x2="1"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient>'
             f'<mask id="dm"><rect x="240" width="260" height="{H}" fill="url(#mf)"/></mask>')
    sw = len(p["status"]) * 7.2 + 34
    b = [f'<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#bg)"/>',
         f'<rect x="240" width="260" height="{H}" fill="url(#dots)" mask="url(#dm)"/>',
         f'<rect x="-200" width="200" height="{H}" fill="url(#sheen)">{animate("x", "-200;500;500", 7, 0, keyTimes="0;.5;1")}</rect>',
         '<rect x="0" y="26" width="4" height="62" rx="2" fill="#fff"/>',
         f'<text x="28" y="40" font-family="{MONO}" font-size="11" letter-spacing="2.5" fill="{T3}">{escape(p["cat"])}</text>',
         f'<g transform="translate({472 - sw:.1f} 24)"><rect width="{sw:.1f}" height="24" rx="12" fill="#fff" fill-opacity=".06" stroke="#fff" stroke-opacity=".3"/>'
         f'<circle cx="14" cy="12" r="3.2" fill="#fff">{animate("opacity", "1;.2;1", 1.5)}</circle>'
         f'<text x="26" y="16" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1" fill="{T1}">{escape(p["status"])}</text></g>',
         f'<text x="28" y="94" font-family="{SANS}" font-size="34" font-weight="900" fill="#fff" filter="none">{escape(p["title"])}</text>']
    for i, line in enumerate(p["desc"]):
        b.append(f'<text x="28" y="{128 + i * 21}" font-family="{SANS}" font-size="14" fill="#b0b0ba">{escape(line)}</text>')
    x = 28
    for t in p["pills"]:
        w = len(t) * 7.4 + 24
        b.append(f'<rect x="{x:.1f}" y="206" width="{w:.1f}" height="26" rx="13" fill="#fff" fill-opacity=".05" stroke="#fff" stroke-opacity=".22"/>'
                 f'<text x="{x + w / 2:.1f}" y="223" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{T1}">{escape(t)}</text>')
        x += w + 8
    b.append(f'<line x1="28" y1="250" x2="472" y2="250" stroke="{LINE}"/>'
             f'<text x="28" y="274" font-family="{MONO}" font-size="12" fill="{T3}">{escape(p["foot"])}</text>'
             f'<text x="472" y="274" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="700" fill="#fff" letter-spacing="1">OPEN</text>'
             f'<text x="476" y="274" font-family="{MONO}" font-size="12" font-weight="700" fill="#fff"><animate attributeName="x" values="476;482;476" dur="1.6s" repeatCount="indefinite"/>&#8594;</text>')
    b.append(f'<g transform="translate(346 62)">{ARTS[p["art"]]()}</g></g>')
    b.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="#fff" stroke-opacity=".16"/>')
    save(p["file"], svg(W, H, defs, "\n".join(b)))


# ---------------------------------------------------------------- STACK
def stack():
    W, H = 1000, 150
    gap, h = 14, 42

    def row(items, y, direction, dur):
        ws = [len(t) * 8.6 + 38 for t in items]
        total = sum(ws) + gap * len(items)
        def pills(off):
            out, x = [], off
            for t, w in zip(items, ws):
                out.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="21" fill="#fff" fill-opacity=".05" stroke="#fff" stroke-opacity=".22"/>'
                           f'<circle cx="{x + 18:.1f}" cy="{y + h / 2}" r="3" fill="#fff" fill-opacity=".8"/>'
                           f'<text x="{x + 30:.1f}" y="{y + 26}" font-family="{SANS}" font-size="15" font-weight="600" fill="{T1}" '
                           f'textLength="{len(t) * 8.6:.1f}" lengthAdjust="spacingAndGlyphs">{escape(t)}</text>')
                x += w + gap
            return "".join(out)
        a, z = (0, -total) if direction == "left" else (-total, 0)
        return (f'<g><animateTransform attributeName="transform" type="translate" values="{a} 0;{z} 0" dur="{dur}s" repeatCount="indefinite"/>'
                f'{pills(0)}{pills(total)}{pills(total * 2)}</g>')

    defs = ('<linearGradient id="ef" x1="0" x2="1"><stop offset="0" stop-color="#000"/><stop offset=".12" stop-color="#fff"/><stop offset=".88" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>'
            f'<mask id="m"><rect width="{W}" height="{H}" fill="url(#ef)"/></mask>')
    body = f'<g mask="url(#m)">{row(STACK_ROW_1, 22, "left", 34)}{row(STACK_ROW_2, 84, "right", 38)}</g>'
    save("stack.svg", svg(W, H, defs, body))


# ------------------------------------------------------------------ CTA
def cta():
    W, H = 1000, 250
    defs = SIL + GLOW + ('<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#15151b"/><stop offset="1" stop-color="#07070a"/></linearGradient>'
                         '<clipPath id="c"><rect width="1000" height="250" rx="22"/></clipPath>'
                         '<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#fff" stroke-opacity=".06"/></pattern>'
                         '<linearGradient id="sw" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
                         '<clipPath id="tc"><text x="500" y="108" text-anchor="middle" font-size="50" font-weight="900" font-family="Segoe UI,Inter,Helvetica,Arial,sans-serif">LET\'S BUILD SOMETHING</text></clipPath>')
    b = [f'<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#grid)"/>']
    for i, (t, x, y) in enumerate([("{ }", 70, 70), ("&lt;/&gt;", 880, 80), ("[ ]", 110, 190), ("( )", 900, 190), ("#", 60, 130), ("//", 940, 135)]):
        b.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{MONO}" font-size="30" font-weight="700" fill="#fff" fill-opacity=".16">{t}'
                 f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -9;0 0" dur="{3 + i * .4:.1f}s" repeatCount="indefinite"/></text>')
    b.append(f'<text x="500" y="108" text-anchor="middle" font-family="{SANS}" font-size="50" font-weight="900" fill="url(#sil)">LET\'S BUILD SOMETHING</text>')
    b.append('<g clip-path="url(#tc)"><rect x="-300" y="50" width="240" height="80" fill="url(#sw)" transform="skewX(-20)">'
             '<animate attributeName="x" values="0;1100;1100" keyTimes="0;.5;1" dur="5s" repeatCount="indefinite"/></rect></g>')
    b.append(f'<text x="500" y="148" text-anchor="middle" font-family="{SANS}" font-size="18" fill="{T2}">A game, an app, a bot, a plugin or a whole backend. Say hi and let us make it real.</text>')
    b.append('<g transform="translate(500 200)"><rect x="-168" y="-24" width="336" height="48" rx="24" fill="none" stroke="#fff">'
             '<animate attributeName="x" values="-168;-190" dur="2.2s" repeatCount="indefinite"/><animate attributeName="width" values="336;380" dur="2.2s" repeatCount="indefinite"/>'
             '<animate attributeName="y" values="-24;-30" dur="2.2s" repeatCount="indefinite"/><animate attributeName="height" values="48;60" dur="2.2s" repeatCount="indefinite"/>'
             '<animate attributeName="rx" values="24;30" dur="2.2s" repeatCount="indefinite"/><animate attributeName="opacity" values=".6;0" dur="2.2s" repeatCount="indefinite"/></rect>'
             '<rect x="-168" y="-24" width="336" height="48" rx="24" fill="#fff"/>'
             f'<text y="6" text-anchor="middle" font-family="{MONO}" font-size="17" font-weight="800" letter-spacing="2" fill="{BG}">DISCORD  /  broravan</text></g></g>')
    b.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="none" stroke="#fff" stroke-opacity=".18"/>')
    save("cta.svg", svg(W, H, defs, "\n".join(b)))


# --------------------------------------------------------------- FOOTER
def footer():
    W, H = 1000, 170
    defs = ('<linearGradient id="w" x1="0" x2="1"><stop offset="0" stop-color="#07070a"/><stop offset="1" stop-color="#7a7a86"/></linearGradient>')
    def wave(y, amp, op, dur):
        a = f"M0 {y} C250 {y - amp} 500 {y + amp} 750 {y} S1000 {y - amp // 2} 1000 {y} V{H} H0Z"
        z = f"M0 {y} C250 {y + amp} 500 {y - amp} 750 {y} S1000 {y + amp // 2} 1000 {y} V{H} H0Z"
        return f'<path fill="url(#w)" opacity="{op}" d="{a}"><animate attributeName="d" values="{a};{z};{a}" dur="{dur}s" repeatCount="indefinite"/></path>'
    b = [wave(92, 30, .35, 7), wave(112, 30, .6, 5), wave(132, 26, 1, 9)]
    for i in range(14):
        x = random.choice([random.randint(30, 330), random.randint(670, 970)]); y = random.randint(10, 80)
        b.append(f'<circle cx="{x}" cy="{y}" r="1.5" fill="#fff"><animate attributeName="opacity" values="0;1;0" dur="{random.randint(2, 5)}s" begin="{i * 0.3:.1f}s" repeatCount="indefinite"/></circle>')
    b.append(f'<text x="500" y="40" text-anchor="middle" font-family="{SANS}" font-size="20" font-weight="700" fill="#fff">Thanks for stopping by.</text>')
    b.append(f'<text x="500" y="64" text-anchor="middle" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{T2}">KEEP BUILDING<tspan fill="#fff">_</tspan></text>')
    save("footer.svg", svg(W, H, defs, "\n".join(b)))


if __name__ == "__main__":
    hero()
    divider()
    for f, n, t, s in [
        ("header-about.svg", "01", "ABOUT", "Who I am and what I am up to"),
        ("header-build.svg", "02", "WHAT I BUILD", "One developer, many disciplines"),
        ("header-projects.svg", "03", "PROJECTS", "Things I have shipped and am shipping"),
        ("header-stack.svg", "04", "TECH STACK", "Tools I reach for"),
        ("header-activity.svg", "05", "ACTIVITY", "Live GitHub stats and contributions"),
        ("header-contact.svg", "06", "CONTACT", "Let us talk"),
    ]:
        header(f, n, t, s)
    glance()
    terminal()
    now()
    capabilities()
    radar()
    bars()
    for p in PROJECTS:
        card(p)
    stack()
    cta()
    footer()
    print("done ->", OUT)
