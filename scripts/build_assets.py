#!/usr/bin/env python3
"""Genera los SVG animados del README del perfil (versiones dark y light).

Uso:  python3 scripts/build_assets.py
Los iconos de marca salen de simple-icons (CC0), cacheados en scripts/icons.json.
"""
import json
import math
import os
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets")
ICONS = json.load(open(os.path.join(ROOT, "scripts", "icons.json"), encoding="utf-8"))

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

THEMES = {
    "dark": dict(bg="#0d1117", card="#161b22", card2="#1c2330", border="#30363d", text="#e6edf3",
                 muted="#8b949e", blue="#58a6ff", green="#3fb950", purple="#d2a8ff", orange="#f0883e",
                 glow1="#1f6feb", glow2="#8957e5", term="#0b0f14"),
    "light": dict(bg="#ffffff", card="#f6f8fa", card2="#eef2f7", border="#d0d7de", text="#1f2328",
                  muted="#59636e", blue="#0969da", green="#1a7f37", purple="#8250df", orange="#bc4c00",
                  glow1="#54aeff", glow2="#c297ff", term="#0d1117"),
}

REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


def svg(w, h, body, style, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>'
            f"<style>{style}{REDUCED}</style>{body}</svg>")


def write(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)


# ---------------------------------------------------------------- HERO
def hero(t, theme):
    W, H = 1200, 360
    lines = [
        ("$ nico deploy --from demo --to production", t["text"]),
        ("✓ discovery & scoping with the customer", t["green"]),
        ("✓ legacy systems integrated (no APIs needed)", t["green"]),
        ("✓ LLM + RAG agents · evals passing in CI", t["green"]),
        ("✓ live · 3,000+ conversations / month", t["green"]),
    ]
    T = 14  # segundos por ciclo
    style = f"""
    .blob{{animation:float 12s ease-in-out infinite alternate}}
    .b2{{animation-duration:15s;animation-direction:alternate-reverse}}
    @keyframes float{{0%{{transform:translate(0,0)}}100%{{transform:translate(60px,-30px)}}}}
    .cursor{{animation:blink 1s steps(1) infinite}}
    @keyframes blink{{50%{{opacity:0}}}}
    .fade{{animation:fadein 1s ease-out both}}
    .d1{{animation-delay:.15s}} .d2{{animation-delay:.35s}} .d3{{animation-delay:.55s}}
    @keyframes fadein{{from{{transform:translateY(10px)}}to{{transform:none}}}}
    """
    body = [f"""
    <defs>
      <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
      <clipPath id="frame"><rect width="{W}" height="{H}" rx="20"/></clipPath>
      <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
        <path d="M32 0H0V32" fill="none" stroke="{t['border']}" stroke-opacity=".45"/>
      </pattern>
    </defs>
    <g clip-path="url(#frame)">
      <rect width="{W}" height="{H}" fill="{t['bg']}"/>
      <rect width="{W}" height="{H}" fill="url(#grid)"/>
      <g filter="url(#blur)" opacity="{0.55 if theme == 'dark' else 0.35}">
        <circle class="blob" cx="260" cy="90" r="150" fill="{t['glow1']}"/>
        <circle class="blob b2" cx="980" cy="290" r="170" fill="{t['glow2']}"/>
      </g>
    </g>
    <rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="20" fill="none" stroke="{t['border']}"/>
    <g font-family="{SANS}">
      <text class="fade" x="60" y="112" font-size="20" fill="{t['muted']}">Hi, I'm</text>
      <text class="fade d1" x="58" y="172" font-size="60" font-weight="800" fill="{t['text']}">Nico López</text>
      <text class="fade d2" x="60" y="214" font-size="22" font-weight="600" fill="{t['blue']}">Forward Deployed / Applied AI Engineer</text>
      <text class="fade d3" x="60" y="250" font-size="17" fill="{t['muted']}">LLMs · RAG · agents in production — Founder @ Autoclínicas</text>
      <g class="fade d3">
        <circle cx="68" cy="292" r="6" fill="{t['green']}"><animate attributeName="r" values="5;7;5" dur="2s" repeatCount="indefinite"/></circle>
        <text x="84" y="298" font-size="16" fill="{t['text']}">Open to FDE · Solutions · Applied AI roles — remote, Americas</text>
      </g>
    </g>"""]
    # Terminal
    tx, ty, tw, th = 630, 50, 520, 262
    body.append(f"""
    <g>
      <rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="14" fill="{t['term']}" stroke="{t['border']}"/>
      <circle cx="{tx+22}" cy="{ty+20}" r="6" fill="#ff5f57"/><circle cx="{tx+42}" cy="{ty+20}" r="6" fill="#febc2e"/>
      <circle cx="{tx+62}" cy="{ty+20}" r="6" fill="#28c840"/>
      <text x="{tx+tw/2}" y="{ty+25}" text-anchor="middle" font-family="{SANS}" font-size="13" fill="#8b949e">~/customer-site — zsh</text>
      <line x1="{tx}" y1="{ty+38}" x2="{tx+tw}" y2="{ty+38}" stroke="#30363d"/>
    </g>""")
    term_colors = {t["text"]: "#e6edf3", t["green"]: "#3fb950"}
    char_w = 9.1
    hold, erase = 3.2, 0.3          # 0-3.2s todo visible, borrado rápido, después se tipea de nuevo
    y0 = ty + 70
    t_cursor = hold + erase + 0.4
    for i, (txt, col) in enumerate(lines):
        typing = 0.035 * len(txt) if i == 0 else 0.6
        a, b = t_cursor, t_cursor + typing
        t_cursor = b + (0.55 if i == 0 else 0.45)
        w = len(txt) * char_w + 12
        k1, k2, ka, kb = hold / T, (hold + erase) / T, a / T, b / T
        y = y0 + i * 33
        body.append(f'<clipPath id="c{i}"><rect x="{tx+20}" y="{y-20}" width="{w:.0f}" height="28">'
                    f'<animate attributeName="width" values="{w:.0f};{w:.0f};0;0;{w:.0f};{w:.0f}" '
                    f'keyTimes="0;{k1:.4f};{k2:.4f};{ka:.4f};{kb:.4f};1" dur="{T}s" repeatCount="indefinite"/></rect></clipPath>'
                    f'<text clip-path="url(#c{i})" x="{tx+22}" y="{y}" font-family="{MONO}" font-size="14.5" '
                    f'fill="{term_colors[col]}">{escape(txt)}</text>')
    yc = y0 + len(lines) * 33
    body.append(f'<rect class="cursor" x="{tx+22}" y="{yc-14}" width="9" height="18" fill="#58a6ff"/>')
    return svg(W, H, "".join(body), style, "Nico López — Forward Deployed / Applied AI Engineer")


# ---------------------------------------------------------------- MÉTRICAS
def metrics(t, theme):
    W, H = 1200, 176
    items = [("3,000+", "WhatsApp chats / month", "Instituto de Cardiología", t["green"]),
             ("+100%", "revenue by month two", "Autoclínicas client", t["blue"]),
             ("500K+", "users on a banking app", "Scotiabank", t["purple"]),
             ("2M+", "citizens on migrated infra", "Municipality of Córdoba", t["orange"])]
    gap, n = 20, len(items)
    cw = (W - gap * (n - 1)) / n
    style = ("@keyframes up{from{transform:translateY(16px)}to{transform:none}}"
             ".c{animation:up .8s cubic-bezier(.2,.7,.2,1) both}"
             "@keyframes bar{from{transform:scaleX(.25)}to{transform:scaleX(1)}}"
             ".bar{transform-box:fill-box;transform-origin:left;animation:bar 1.4s cubic-bezier(.2,.7,.2,1) both}"
             "@keyframes shine{0%{transform:translateX(-300px)}60%,100%{transform:translateX(1500px)}}"
             ".shine{animation:shine 6s ease-in-out infinite 2s}")
    body = ['<defs><linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
            '<stop offset=".5" stop-color="#fff" stop-opacity=".09"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>'
            f'</linearGradient><clipPath id="cards">']
    for i in range(n):
        body.append(f'<rect x="{i*(cw+gap):.1f}" y="1" width="{cw:.1f}" height="{H-2}" rx="16"/>')
    body.append("</clipPath></defs>")
    for i, (num, label, src, col) in enumerate(items):
        x = i * (cw + gap)
        d = 0.15 * i
        body.append(f"""<g class="c" style="animation-delay:{d:.2f}s">
          <rect x="{x+.5:.1f}" y="1" width="{cw-1:.1f}" height="{H-2}" rx="16" fill="{t['card']}" stroke="{t['border']}"/>
          <text x="{x+24:.1f}" y="72" font-family="{SANS}" font-size="46" font-weight="800" fill="{col}">{escape(num)}</text>
          <rect class="bar" style="animation-delay:{d+.3:.2f}s" x="{x+24:.1f}" y="88" width="{cw-48:.1f}" height="4" rx="2" fill="{col}" opacity=".85"/>
          <text x="{x+24:.1f}" y="122" font-family="{SANS}" font-size="16" font-weight="600" fill="{t['text']}">{escape(label)}</text>
          <text x="{x+24:.1f}" y="148" font-family="{SANS}" font-size="14" fill="{t['muted']}">{escape(src)}</text>
        </g>""")
    body.append(f'<g clip-path="url(#cards)"><rect class="shine" x="0" y="0" width="260" height="{H}" fill="url(#sh)" '
                f'transform="skewX(-20)"/></g>' if theme == "dark" else "")
    return svg(W, H, "".join(body), style, "Impact: 3,000+ conversations per month, +100% revenue, 500K+ users, 2M+ citizens")


# ---------------------------------------------------------------- LOOP FDE
def loop(t, theme):
    W, H = 1200, 330
    cx, cy, L, r = 600, 170, 720, 105
    P = 2 * L + 2 * math.pi * r
    x0, x1 = cx - L / 2, cx + L / 2

    def point(s):
        s %= P
        if s < L:  # arriba, izquierda -> derecha
            return x0 + s, cy - r
        s -= L
        if s < math.pi * r:  # curva derecha
            a = -math.pi / 2 + s / r
            return x1 + r * math.cos(a), cy + r * math.sin(a)
        s -= math.pi * r
        if s < L:  # abajo, derecha -> izquierda
            return x1 - s, cy + r
        s -= L
        a = math.pi / 2 + s / r
        return x0 + r * math.cos(a), cy + r * math.sin(a)

    path = (f"M{x0},{cy-r} H{x1} A{r},{r} 0 0 1 {x1},{cy+r} H{x0} A{r},{r} 0 0 1 {x0},{cy-r} Z")
    steps = ["Discovery", "Scoping", "Legacy & API integration", "LLMs · RAG · agents",
             "Evals & regressions", "Deploy & monitor", "Iterate after go-live"]
    cols = [t["blue"], t["blue"], t["purple"], t["purple"], t["green"], t["orange"], t["orange"]]
    T, n = 14, len(steps)
    tail = 150
    style = (f"@keyframes run{{from{{stroke-dashoffset:{tail}}}to{{stroke-dashoffset:{tail-P:.1f}}}}}"
             f".comet{{stroke-dasharray:{tail} {P-tail:.1f};animation:run {T}s linear infinite}}")
    body = [f"""<defs>
      <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5" result="b"/>
        <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
      <linearGradient id="bgg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['card']}"/><stop offset="1" stop-color="{t['card2']}"/></linearGradient>
    </defs>
    <rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="20" fill="url(#bgg)" stroke="{t['border']}"/>
    <path d="{path}" fill="none" stroke="{t['border']}" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/>
    <path class="comet" d="{path}" fill="none" stroke="{t['blue']}" stroke-width="4" stroke-linecap="round" filter="url(#glow)"/>
    <circle r="7" fill="{t['blue']}" filter="url(#glow)">
      <animateMotion dur="{T}s" repeatCount="indefinite" path="{path}"/>
    </circle>
    <text x="{cx}" y="{cy-8}" text-anchor="middle" font-family="{SANS}" font-size="26" font-weight="800" fill="{t['text']}">I own the whole loop</text>
    <text x="{cx}" y="{cy+24}" text-anchor="middle" font-family="{SANS}" font-size="16" fill="{t['muted']}">From the first customer call to iteration after go-live</text>"""]
    css = []
    for i, (label, col) in enumerate(zip(steps, cols)):
        s = (i + 0.5) * P / n
        px, py = point(s)
        delay = s / P * T
        w = len(label) * 8.6 + 34
        css.append(f".n{i}{{animation:pulse {T}s linear infinite;animation-delay:{delay - T:.2f}s}}")
        body.append(f"""<g class="n{i}" style="--c:{col}">
          <rect x="{px-w/2:.1f}" y="{py-18:.1f}" width="{w:.1f}" height="36" rx="18" fill="{t['bg']}" stroke="{col}" stroke-width="1.5"/>
          <text x="{px:.1f}" y="{py+5.5:.1f}" text-anchor="middle" font-family="{SANS}" font-size="15" font-weight="600" fill="{t['text']}">{escape(label)}</text>
        </g>""")
    style += ("@keyframes pulse{0%{transform:scale(1)}3%{transform:scale(1.12)}9%,100%{transform:scale(1)}}"
              "[class^=n]{transform-box:fill-box;transform-origin:center}" + "".join(css))
    return svg(W, H, "".join(body), style,
               "Delivery loop: discovery, scoping, legacy integration, LLMs/RAG/agents, evals, deploy, iterate")


# ---------------------------------------------------------------- STACK
def stack(t, theme):
    groups = [
        ("AI & LLMs", [("OpenAI", None, "#10a37f"), ("Anthropic", "anthropic", None), ("Qdrant", "qdrant", None),
                       ("Deepgram", "deepgram", None), ("ElevenLabs", "elevenlabs", None), ("WebRTC / SIP", "webrtc", None)]),
        ("Automation", [("n8n", "n8n", "#EA4B71"), ("Make", "make", None), ("WhatsApp Business API", "whatsapp", None)]),
        ("Infra & DevOps", [("AWS", None, "#FF9900"), ("DigitalOcean", "digitalocean", None), ("Terraform", "terraform", None),
                            ("Docker", "docker", "#2496ED"), ("Jenkins", "jenkins", None), ("GitHub Actions", "githubactions", None),
                            ("Linux", "linux", None)]),
        ("Quality", [("Playwright", None, "#2EAD33"), ("LLM evals in CI", None, None), ("Jira", "jira", None)]),
    ]
    W, row_h, top = 1200, 64, 12
    H = top * 2 + row_h * len(groups)
    style = ("@keyframes pop{from{transform:translateY(8px)}to{transform:none}}"
             ".chip{animation:pop .5s ease-out both}")
    body = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="{t["card"]}" stroke="{t["border"]}"/>']
    k = 0
    for gi, (gname, items) in enumerate(groups):
        y = top + gi * row_h + row_h / 2
        body.append(f'<text x="28" y="{y+6:.0f}" font-family="{SANS}" font-size="15" font-weight="700" '
                    f'fill="{t["muted"]}">{escape(gname.upper())}</text>')
        if gi:
            body.append(f'<line x1="24" x2="{W-24}" y1="{y-row_h/2:.0f}" y2="{y-row_h/2:.0f}" stroke="{t["border"]}"/>')
        x = 200
        for label, slug, color in items:
            icon = ICONS.get(slug) if slug else None
            col = color or (("#" + icon["hex"]) if icon else t["muted"])
            if theme == "dark" and col.lower() in ("#000000", "#191919", "#333333", "#232f3e"):
                col = "#e6edf3"
            w = len(label) * 8.7 + (50 if icon else 42)
            body.append(f'<g class="chip" style="animation-delay:{0.04*k:.2f}s">'
                        f'<rect x="{x}" y="{y-17:.0f}" width="{w:.0f}" height="34" rx="17" fill="{t["bg"]}" stroke="{t["border"]}"/>')
            if icon:
                body.append(f'<svg x="{x+12}" y="{y-9:.0f}" width="18" height="18" viewBox="0 0 24 24">'
                            f'<path fill="{col}" d="{icon["path"]}"/></svg>')
                tx = x + 38
            else:
                body.append(f'<circle cx="{x+17}" cy="{y:.0f}" r="5" fill="{col}"/>')
                tx = x + 28
            body.append(f'<text x="{tx}" y="{y+5:.0f}" font-family="{SANS}" font-size="14" font-weight="600" '
                        f'fill="{t["text"]}">{escape(label)}</text></g>')
            x += w + 10
            k += 1
    return svg(W, H, "".join(body), style, "Tech stack")


# ---------------------------------------------------------------- CARDS OPEN SOURCE
def wrap(text, n):
    out, line = [], ""
    for w in text.split():
        if len(line) + len(w) + 1 > n:
            out.append(line)
            line = w
        else:
            line = (line + " " + w).strip()
    return out + [line]


def card(t, theme, title, desc, tags, badge):
    W, H = 590, 190
    lines = wrap(desc, 70)
    body = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="{t["card"]}" stroke="{t["border"]}"/>',
            f'<svg x="24" y="24" width="22" height="22" viewBox="0 0 16 16"><path fill="{t["muted"]}" d="M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.249.249 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z"/></svg>',
            f'<text x="56" y="42" font-family="{SANS}" font-size="20" font-weight="700" fill="{t["blue"]}">{escape(title)}</text>']
    if badge:
        bw = len(badge) * 7.6 + 20
        body.append(f'<rect x="{W-24-bw:.0f}" y="22" width="{bw:.0f}" height="26" rx="13" fill="none" stroke="{t["border"]}"/>'
                    f'<text x="{W-24-bw/2:.0f}" y="40" text-anchor="middle" font-family="{SANS}" font-size="13" '
                    f'fill="{t["muted"]}">{escape(badge)}</text>')
    for i, ln in enumerate(lines[:3]):
        body.append(f'<text x="24" y="{82+i*24}" font-family="{SANS}" font-size="15" fill="{t["muted"]}">{escape(ln)}</text>')
    x = 24
    for tag, col in tags:
        tw = len(tag) * 7.4 + 22
        body.append(f'<rect x="{x}" y="{H-44}" width="{tw:.0f}" height="26" rx="13" fill="{col}" fill-opacity=".14"/>'
                    f'<text x="{x+tw/2:.0f}" y="{H-26}" text-anchor="middle" font-family="{SANS}" font-size="13" '
                    f'font-weight="600" fill="{col}">{escape(tag)}</text>')
        x += tw + 8
    style = ".r{animation:up .7s ease-out both}@keyframes up{from{transform:translateY(10px)}to{transform:none}}"
    return svg(W, H, '<g class="r">' + "".join(body) + "</g>", style, title)


def main():
    os.makedirs(OUT, exist_ok=True)
    for theme, t in THEMES.items():
        write(f"hero-{theme}.svg", hero(t, theme))
        write(f"metrics-{theme}.svg", metrics(t, theme))
        write(f"loop-{theme}.svg", loop(t, theme))
        write(f"stack-{theme}.svg", stack(t, theme))
        write(f"card-recursos-{theme}.svg", card(
            t, theme, "recursos-testing",
            "Curated testing & QA resources in Spanish and English: learning path, courses, books, "
            "practice sites, tools and AI for testing. Links verified every week by CI.",
            [("QA", t["green"]), ("Testing", t["blue"]), ("AI", t["purple"])], "★ 300+"))
        write(f"card-entrevistas-{theme}.svg", card(
            t, theme, "hackeando-las-entrevistas",
            "Spanish-language guide to software job interviews, stage by stage: HR, technical "
            "challenge, technical and behavioral interviews, and what to ask the company.",
            [("Careers", t["orange"]), ("Interviews", t["blue"]), ("Community", t["green"])], None))
    print("ok:", sorted(os.listdir(OUT)))


if __name__ == "__main__":
    main()
