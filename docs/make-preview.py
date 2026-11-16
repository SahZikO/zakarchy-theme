"""Draws preview.png, the thumbnail Omarchy's theme menu shows for Zakarchy.

  python3 docs/make-preview.py <wallpaper.jpg> <blurred-wallpaper.jpg> out.svg
  rsvg-convert -w 2560 -h 1440 out.svg -o preview.png

A mock desktop: the wallpaper, the Omarchy bar, frosted windows wearing the
lavender -> orchid border gradient, fastfetch, Neovim, a notification and a
lofi music card.
"""
import html, random, sys

wall, blurred, out = sys.argv[1:4]
W, H = 2560, 1440
C = dict(bg="#16121f", dbg="#110d19", darker="#0b0812", lighter="#221b31", sel="#3a2d5c",
         muted="#7a6b9a", fg="#ddd3f5", dfg="#a395c4", bfg="#f2ecff", accent="#b794f6",
         mag="#e29bf2", deep="#7c5cd6", yellow="#f5cf8f", green="#a8e0c5", blue="#8fa8ff",
         cyan="#94c8f0", red="#f47fa4", orange="#f2a57e")
MONO = "CaskaydiaMono Nerd Font, JetBrains Mono, monospace"
o = []
add = o.append
esc = html.escape


def text(x, y, s, fill, size=22, weight=400, anchor="start", extra=""):
    add(f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}" xml:space="preserve" {extra}>{esc(s)}</text>')


def spans(x, y, parts, size=22):
    inner = "".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for t, c in parts)
    add(f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" xml:space="preserve">{inner}</text>')


def window(i, x, y, w, h, title=None, alpha=0.84):
    """Frosted glass window: blurred wallpaper behind a translucent surface."""
    add(f'<clipPath id="c{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/></clipPath>')
    add(f'<rect x="{x+10}" y="{y+22}" width="{w}" height="{h}" rx="14" fill="#000" opacity=".5" filter="url(#shadow)"/>')
    add(f'<rect x="{x-14}" y="{y-14}" width="{w+28}" height="{h+28}" rx="26" fill="{C["accent"]}" opacity=".10" filter="url(#glow)"/>')
    add(f'<g clip-path="url(#c{i})"><image href="{blurred}" x="0" y="0" width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{C["bg"]}" opacity="{alpha}"/></g>')
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="none" stroke="url(#border)" stroke-width="3"/>')


add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
add('<defs>'
    f'<linearGradient id="border" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{C["deep"]}"/>'
    f'<stop offset=".45" stop-color="{C["accent"]}"/><stop offset="1" stop-color="{C["mag"]}"/></linearGradient>'
    f'<linearGradient id="bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{C["accent"]}"/><stop offset="1" stop-color="{C["mag"]}"/></linearGradient>'
    f'<radialGradient id="moon" cx="40%" cy="40%" r="60%"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#ece3ff"/><stop offset="1" stop-color="#c7b0ff"/></radialGradient>'
    f'<linearGradient id="vignette" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b0812" stop-opacity="0"/><stop offset=".7" stop-color="#0b0812" stop-opacity="0"/><stop offset="1" stop-color="#0b0812" stop-opacity=".6"/></linearGradient>'
    '<filter id="shadow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="22"/></filter>'
    '<filter id="glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="18"/></filter>'
    '<filter id="textshadow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>'
    '<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>'
    '</defs>')

# wallpaper
add(f'<image href="{wall}" x="0" y="0" width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice"/>')
add(f'<rect width="{W}" height="{H}" fill="url(#vignette)"/>')

# ── bar ──────────────────────────────────────────────────────────────────────
add(f'<clipPath id="cbar"><rect x="0" y="0" width="{W}" height="46"/></clipPath>')
add(f'<g clip-path="url(#cbar)"><image href="{blurred}" x="0" y="0" width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice"/>'
    f'<rect width="{W}" height="46" fill="{C["bg"]}" opacity=".8"/></g>')
text(28, 32, "", C["accent"], 24)  # arch logo
for n, ws in enumerate("12345"):
    x = 80 + n * 40
    if n == 0:
        add(f'<rect x="{x-14}" y="10" width="30" height="26" rx="8" fill="{C["accent"]}"/>')
        text(x+1, 30, ws, C["bg"], 20, 700, "middle")
    else:
        text(x+1, 30, ws, C["fg"] if n < 3 else C["muted"], 20, 400, "middle")
text(W/2, 31, "Monday 23:41", C["fg"], 21, 500, "middle")
text(W/2 - 105, 31, "\U000f0594", C["accent"], 21, 400, "middle")  # moon
icons = ["", "", "", "\U000f0079"]
for n, ic in enumerate(icons):
    text(W - 210 + n * 42, 31, ic, C["fg"], 20, 400, "middle")
text(W - 30, 31, "87%", C["fg"], 20, 400, "end")

# ── fastfetch terminal (top right) ───────────────────────────────────────────
fx, fy, fw, fh = 1380, 82, 1150, 560
window(1, fx, fy, fw, fh)
spans(fx + 36, fy + 56, [("~ ", C["accent"]), ("❯ ", C["mag"]), ("fastfetch", C["fg"])], 24)
# crescent moon logo with stars
cx, cy = fx + 215, fy + 290
add(f'<circle cx="{cx}" cy="{cy}" r="150" fill="{C["accent"]}" opacity=".18" filter="url(#soft)"/>')
add(f'<mask id="cres"><rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="#fff"/><circle cx="{cx+62}" cy="{cy-48}" r="112" fill="#000"/></mask>')
add(f'<circle cx="{cx}" cy="{cy}" r="125" fill="url(#moon)" mask="url(#cres)"/>')
for sx, sy, s in [(cx+95, cy+40, 13), (cx+60, cy+105, 8), (cx+130, cy-85, 9), (cx-115, cy-110, 7)]:
    add(f'<path d="M{sx} {sy-s} Q{sx} {sy} {sx+s} {sy} Q{sx} {sy} {sx} {sy+s} Q{sx} {sy} {sx-s} {sy} Q{sx} {sy} {sx} {sy-s}Z" fill="{C["bfg"]}"/>')
text(cx, fy + 500, "zakarchy", C["accent"], 30, 700, "middle", 'letter-spacing="6"')

ix, iy, lh = fx + 470, fy + 120, 40
spans(ix, iy, [("zakaria", C["accent"]), ("@", C["fg"]), ("zakarchy", C["mag"])], 25)
text(ix, iy + 18, "─" * 26, C["muted"], 22)
info = [("\U000f08c7  OS", "Omarchy (Arch Linux)"), ("  WM", "Hyprland"),
        ("\U000f03d8  Theme", "Zakarchy"), ("\U000f0dbb  Icons", "Yaru-purple"),
        ("  Shell", "zsh + starship"), ("\U000f0bb2  Font", "CaskaydiaMono Nerd"),
        ("\U000f0594  Mood", "cozy, purple, 23:41")]
cols = [C["accent"], C["mag"], C["blue"], C["green"], C["yellow"], C["cyan"], C["red"]]
for n, (k, v) in enumerate(info):
    spans(ix, iy + 62 + n * lh, [(f"{k:<11}", cols[n]), (v, C["fg"])], 23)
pal = [C["darker"], C["red"], C["green"], C["yellow"], C["blue"], C["mag"], C["cyan"], C["fg"]]
for n, col in enumerate(pal):
    add(f'<rect x="{ix + n*62}" y="{iy + 360}" width="50" height="34" rx="9" fill="{col}" stroke="{C["sel"]}" stroke-width="2"/>')

# ── neovim (bottom right) ────────────────────────────────────────────────────
nx, ny, nw, nh = 1380, 666, 1150, 742
window(2, nx, ny, nw, nh)
add(f'<rect x="{nx}" y="{ny}" width="300" height="{nh}" fill="{C["darker"]}" opacity=".35" clip-path="url(#c2)"/>')
tree = [("  zakarchy", C["accent"]), ("   backgrounds", C["blue"]), ("   docs", C["blue"]),
        ("   colors.toml", C["fg"]), ("   hyprland.lua", C["fg"]), ("   shell.toml", C["fg"]),
        ("   neovim.lua", C["fg"]), ("   main.rs", C["mag"]), ("   README.md", C["fg"])]
for n, (t, c) in enumerate(tree):
    if n == 7:
        add(f'<rect x="{nx+3}" y="{ny + 28 + n*42}" width="294" height="40" fill="{C["sel"]}" opacity=".7"/>')
    text(nx + 22, ny + 56 + n * 42, t, c, 21)
K, F, S, N, T, P, M = C["mag"], C["blue"], C["green"], C["orange"], C["yellow"], C["fg"], C["muted"]
code = [
    [("// a cozy night in the terminal", M)],
    [("use ", K), ("std::time::", P), ("Night", T), (";", P)],
    [],
    [("fn ", K), ("main", F), ("() {", P)],
    [("    let ", K), ("mut ", K), ("me ", P), ("= ", C["cyan"]), ("Dev", T), ("::", P), ("new", F), ("(", P), ('"you"', S), (");", P)],
    [("    let ", K), ("tea ", P), ("= ", C["cyan"]), ("Mug", T), ("::", P), ("fill", F), ("(", P), ('"lavender"', S), (");", P)],
    [],
    [("    while ", K), ("Night", T), ("::", P), ("is_cozy", F), ("() {", P)],
    [("        me", P), (".", P), ("sip", F), ("(&", P), ("tea", P), (");", P)],
    [("        me", P), (".", P), ("code", F), ("(", P), ("lofi", P), ("::", P), ("beats", F), ("());", P)],
    [("        if ", K), ("me", P), (".", P), ("bugs", F), ("() == ", P), ("0", N), (" { ", P), ("break", K), (" }", P)],
    [("    }", P)],
    [("    me", P), (".", P), ("dream", F), ("(", P), ("in_purple", P), (");", P)],
    [("}", P)],
]
for n, line in enumerate(code):
    y = ny + 58 + n * 44
    cur = n == 9
    if cur:
        add(f'<rect x="{nx+300}" y="{y-31}" width="{nw-303}" height="44" fill="{C["lighter"]}"/>')
    text(nx + 352, y, f"{n+1:>2}", C["accent"] if cur else C["muted"], 22, 700 if cur else 400, "end")
    spans(nx + 380, y, line, 23)
add(f'<rect x="{nx + 380 + 31*13.8:.0f}" y="{ny + 58 + 9*44 - 28}" width="14" height="36" fill="{C["accent"]}"/>')
# statusline
sy = ny + nh - 52
add(f'<rect x="{nx+3}" y="{sy}" width="{nw-6}" height="49" fill="{C["darker"]}" opacity=".75" clip-path="url(#c2)"/>')
add(f'<rect x="{nx+16}" y="{sy+9}" width="122" height="32" rx="8" fill="{C["accent"]}"/>')
text(nx + 77, sy + 33, "NORMAL", C["bg"], 20, 700, "middle")
text(nx + 160, sy + 33, " main    main.rs", C["dfg"], 20)
text(nx + nw - 24, sy + 33, "\U000f02d1 10:31   utf-8", C["mag"], 20, 400, "end")

# ── notification (top left) ──────────────────────────────────────────────────
ax, ay, aw, ah = 34, 82, 560, 120
window(3, ax, ay, aw, ah, alpha=.88)
add(f'<circle cx="{ax+60}" cy="{ay+60}" r="32" fill="{C["sel"]}"/>')
text(ax + 60, ay + 72, "\U000f0594", C["accent"], 32, 400, "middle")
text(ax + 112, ay + 50, "Good evening ☾", C["bfg"], 24, 700)
text(ax + 112, ay + 86, "14 cozy wallpapers are ready", C["dfg"], 21)

# ── lofi music card (bottom left) ────────────────────────────────────────────
mx, my, mw, mh = 34, 1228, 640, 180
window(4, mx, my, mw, mh, alpha=.86)
add(f'<clipPath id="art"><rect x="{mx+22}" y="{my+22}" width="136" height="136" rx="14"/></clipPath>')
add(f'<image href="{wall}" x="{mx+22}" y="{my+22}" width="136" height="136" preserveAspectRatio="xMidYMid slice" clip-path="url(#art)"/>')
text(mx + 184, my + 62, "lofi beats to code to", C["bfg"], 25, 700)
text(mx + 184, my + 96, "purple hour radio", C["dfg"], 21)
add(f'<rect x="{mx+184}" y="{my+124}" width="420" height="8" rx="4" fill="{C["sel"]}"/>')
add(f'<rect x="{mx+184}" y="{my+124}" width="262" height="8" rx="4" fill="url(#bar)"/>')
add(f'<circle cx="{mx+446}" cy="{my+128}" r="10" fill="{C["bfg"]}"/>')
text(mx + 184, my + 160, "        ", C["fg"], 19)
text(mx + 604, my + 160, "2:41 / 4:08", C["muted"], 18, 400, "end")

# wordmark
for f, op in (('filter="url(#textshadow)"', ".9"), ("", "1")):
    fill = "#0b0812" if f else C["bfg"]
    text(48, 1130, "zakarchy", fill, 80, 800, "start", f'letter-spacing="10" opacity="{op}" {f}')
    text(52, 1182, "a cozy purple night for omarchy", "#0b0812" if f else C["fg"], 27, 500, "start", f'letter-spacing="3" opacity="{op}" {f}')

add('</svg>')
open(out, "w").write("\n".join(o))
