import random, html, sys
random.seed(7)
W, H = 3840, 2160
C = dict(bg="#16121f", darker="#0b0812", lighter="#221b31", sel="#3a2d5c", muted="#7a6b9a",
         fg="#ddd3f5", dfg="#a395c4", accent="#b794f6", mag="#e29bf2", deep="#7c5cd6",
         yellow="#f5cf8f", green="#a8e0c5", blue="#8fa8ff", cyan="#94c8f0", red="#f47fa4", orange="#f2a57e")

# code: list of lines, each a list of (text, colour)
K, F, S, N, T, P, M = C["mag"], C["blue"], C["green"], C["orange"], C["yellow"], C["fg"], C["muted"]
code = [
    [("// a cozy night in the terminal", M)],
    [("use ", K), ("std::time::", P), ("Night", T), (";", P)],
    [],
    [("fn ", K), ("main", F), ("() {", P)],
    [("    let ", K), ("mut ", K), ("me ", P), ("= ", C["cyan"]), ("Dev", T), ("::", P), ("new", F), ("(", P), ('"zakaria"', S), (");", P)],
    [("    let ", K), ("tea ", P), ("= ", C["cyan"]), ("Mug", T), ("::", P), ("fill", F), ("(", P), ('"lavender"', S), (");", P)],
    [],
    [("    while ", K), ("Night", T), ("::", P), ("is_cozy", F), ("() {", P)],
    [("        me", P), (".", P), ("sip", F), ("(&", P), ("tea", P), (");", P)],
    [("        me", P), (".", P), ("code", F), ("(", P), ("lofi", P), ("::", P), ("beats", F), ("());", P)],
    [("        if ", K), ("me", P), (".", P), ("bugs", F), ("() == ", P), ("0", N), (" {", P)],
    [("            break", K), (";  ", P), ("// ship it ✨", M)],
    [("        }", P)],
    [("    }", P)],
    [],
    [("    me", P), (".", P), ("dream", F), ("(", P), ("in_purple", P), (");", P)],
    [("}", P)],
]

o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
o.append('<defs>')
o.append(f'<radialGradient id="sky" cx="70%" cy="20%" r="95%"><stop offset="0" stop-color="#3b2366"/><stop offset=".45" stop-color="#1c1430"/><stop offset="1" stop-color="{C["darker"]}"/></radialGradient>')
o.append(f'<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{C["accent"]}" stop-opacity=".22"/><stop offset="1" stop-color="{C["accent"]}" stop-opacity="0"/></radialGradient>')
o.append(f'<radialGradient id="moon" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#f2ecff"/><stop offset=".7" stop-color="#e6dbff"/><stop offset="1" stop-color="#cbb6ff"/></radialGradient>')
o.append(f'<linearGradient id="border" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{C["deep"]}"/><stop offset=".5" stop-color="{C["accent"]}"/><stop offset="1" stop-color="{C["mag"]}"/></linearGradient>')
o.append('<filter id="blur"><feGaussianBlur stdDeviation="60"/></filter>')
o.append('<filter id="soft"><feGaussianBlur stdDeviation="3"/></filter>')
o.append('</defs>')
o.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
# stars
for _ in range(420):
    x, y = random.uniform(0, W), random.uniform(0, H * 0.95)
    r = random.choice([1.2, 1.6, 2, 2.4, 3.2])
    op = random.uniform(.25, .9)
    col = random.choice([C["fg"], C["fg"], C["accent"], C["mag"], "#ffffff"])
    o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{col}" opacity="{op:.2f}"/>')
# a few sparkles
for x, y, s in [(560, 330, 26), (3120, 1720, 22), (1060, 1880, 18), (3500, 980, 16), (300, 1500, 20)]:
    o.append(f'<path d="M{x} {y-s} Q{x} {y} {x+s} {y} Q{x} {y} {x} {y+s} Q{x} {y} {x-s} {y} Q{x} {y} {x} {y-s}Z" fill="{C["fg"]}" opacity=".85"/>')
# moon
mx, my = 3060, 470
o.append(f'<circle cx="{mx}" cy="{my}" r="520" fill="url(#glow)"/>')
o.append(f'<mask id="cres"><rect width="{W}" height="{H}" fill="#fff"/><circle cx="{mx+85}" cy="{my-60}" r="170" fill="#000"/></mask>')
o.append(f'<circle cx="{mx}" cy="{my}" r="190" fill="url(#moon)" mask="url(#cres)"/>')
# hills silhouette
o.append(f'<path d="M0 1880 C 600 1700, 1100 1820, 1700 1760 S 2900 1640, 3840 1780 L3840 2160 L0 2160Z" fill="#120d1c"/>')
o.append(f'<path d="M0 1990 C 700 1880, 1500 2010, 2300 1930 S 3400 1880, 3840 1960 L3840 2160 L0 2160Z" fill="#0b0812"/>')

# editor window
wx, wy, ww, wh = 520, 380, 2000, 1380
o.append(f'<rect x="{wx+30}" y="{wy+50}" width="{ww}" height="{wh}" rx="34" fill="#000" opacity=".55" filter="url(#blur)"/>')
o.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="30" fill="{C["bg"]}" fill-opacity=".9" stroke="url(#border)" stroke-width="5"/>')
o.append(f'<path d="M{wx+3} {wy+120} H{wx+ww-3}" stroke="{C["sel"]}" stroke-width="3"/>')
for i, col in enumerate([C["red"], C["yellow"], C["green"]]):
    o.append(f'<circle cx="{wx+70+i*58}" cy="{wy+60}" r="18" fill="{col}"/>')
font = "CaskaydiaMono Nerd Font, JetBrains Mono, monospace"
o.append(f'<text x="{wx+ww/2}" y="{wy+74}" text-anchor="middle" font-family="{font}" font-size="40" fill="{C["dfg"]}">~/dreams/main.rs</text>')
fs, lh = 54, 62
y0 = wy + 225
for i, line in enumerate(code):
    y = y0 + i * lh
    o.append(f'<text x="{wx+60}" y="{y}" text-anchor="start" font-family="{font}" font-size="{fs}" fill="{C["muted"]}" opacity=".6">{i+1:>2}</text>')
    if i == 9:
        o.append(f'<rect x="{wx+4}" y="{y-48}" width="{ww-8}" height="{lh}" fill="{C["lighter"]}"/>')
        o.append(f'<text x="{wx+60}" y="{y}" font-family="{font}" font-size="{fs}" fill="{C["accent"]}">{i+1:>2}</text>')
    spans = "".join(f'<tspan fill="{c}">{html.escape(t)}</tspan>' for t, c in line)
    o.append(f'<text x="{wx+200}" y="{y}" font-family="{font}" font-size="{fs}" xml:space="preserve">{spans}</text>')
# cursor after line 10
o.append(f'<rect x="{wx+200+ 31*fs*0.6+4:.0f}" y="{y0+9*lh-46}" width="30" height="58" fill="{C["accent"]}" opacity=".9"/>')
# status line
o.append(f'<rect x="{wx+3}" y="{wy+wh-86}" width="{ww-6}" height="83" rx="0" fill="{C["darker"]}" opacity=".7"/>')
o.append(f'<rect x="{wx+40}" y="{wy+wh-70}" width="200" height="52" rx="12" fill="{C["accent"]}"/>')
o.append(f'<text x="{wx+140}" y="{wy+wh-31}" text-anchor="middle" font-family="{font}" font-size="36" font-weight="700" fill="{C["bg"]}">NORMAL</text>')
o.append(f'<text x="{wx+280}" y="{wy+wh-31}" font-family="{font}" font-size="36" xml:space="preserve" fill="{C["dfg"]}">main.rs   rust   utf-8</text>')
o.append(f'<text x="{wx+ww-50}" y="{wy+wh-31}" text-anchor="end" font-family="{font}" font-size="36" fill="{C["mag"]}">♥ 10:41</text>')
# signature
o.append(f'<text x="{W-120}" y="{H-90}" text-anchor="end" font-family="{font}" font-size="44" fill="{C["accent"]}" opacity=".75">zakarchy</text>')
o.append('</svg>')
open(sys.argv[1], "w").write("\n".join(o))
