"""The terminu family's cards for a member's film, 1920x1080: the title card, a card per chapter, the install card
(handoff.json spec.cards: Vorge's cards.py calls main(take, at)). Moved out of the gittu film's tools when they were
split (2026-12-11): the designs are as they were; the member's facts come from handoff.json product, its words from the
cues (thumbnail, chapters, install_card), the fonts from the family's look (spec.look, spec.fonts).

The title and install cards are adapted from terminu's .local/family-video/tools/title_card.py (the family's social
preview, settled with gittu on 2026-11-24): drawn in a 1280x720 space and rendered at 1.5x, with the family's colours,
grid, lights, scanlines and grain; the title card keeps the social preview's layout with the app's real screen (a
frame of the take) tipped on the right.
What is there to be known by sight and what is there to be read look different (user 2026-12-10, through vorge): the
pixel font (Tiny5) and the gold glow are only for the app's name; every line to be read is in the take's own font
(JetBrainsMono), plain, at least READ high, so it can still be read with the film 400 px wide. The chapter cards are
plain: CHAPTER n, the title (a claim, one word of it in gold), a grey line of what the chapter shows, a faint number;
three layers, so the film can fade them in one after another. The thumbnail (frame 0 of the film, and
out/thumbnail.png): the app's own screen, dimmed, with two big lines, one white and one gold.
Needs rsvg-convert, magick, Tiny5 and JetBrainsMono (the files in spec.fonts, the names in the look).

From the film's folder: $VORGE_PY -I <Vorge's tools>/cards.py <take.mp4> <time of a full screen in the take>
Writes work/cards/title.png, chapter-<n>-0/1/2.png (each chapter with a chapter card in the cues), install.png and
install.json (the boxes of its parts, for the cues' card:<part>), thumb.png (layers in work/cards/layers) and
out/thumbnail.png.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import cfg  # Vorge's (its tools' folder is on the path: this file is loaded by its cards.py)

B = cfg.FILM
OUT = cfg.WORK / "cards"
LAYERS = OUT / "layers"
CUES = cfg.CUES
P = cfg.PRODUCT
APP, TAGLINE, OWNER, VERSION = P["name"], P["tagline"], P["owner"], P["version"]
ICON = Path(P["icon"])  # the repo's own icon
FILM_W, TAKE_H = 1920, cfg.LOOK["terminal"]["take_h"]  # the film, and the take's part of it
W, H, S = 1280, 720, 1.5
BG, GOLD, ACCENT, CYAN, MAGENTA = "#05060a", "#f2b753", "#7aa8ff", "#4cc9f0", "#ff3d9a"
FG, MUTED, FAINT = "#eceef2", "#9aa1ad", "#5f6672"
PIXEL, MONO = cfg.LOOK["cards"]["pixel_font"], cfg.LOOK["terminal"]["font"]  # the take's own font
PIXEL_FILE = cfg.font("pixel") or PIXEL
MONO_FILE, MONO_BOLD_FILE = cfg.font("mono") or MONO, cfg.font("mono_bold") or MONO
LEFT_END = 560
READ = 21  # the smallest text on a card, in the 1280 space: 31.5 px in the film, 6.6 px with the film 400 px wide


def run(*a):
    subprocess.run(a, check=True, capture_output=True)


def width(text, font, size):
    out = subprocess.run(["magick", "-font", font, "-pointsize", str(size), f"label:{text}", "-format", "%w", "info:"],
                         check=True, capture_output=True, text=True).stdout
    return int(out)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


icon = ICON.read_text(encoding="utf-8")
icon = re.sub(r'<rect x="0" y="0" width="250" height="250" fill="#000000"/>', "", icon)
icon_body = re.sub(r"^.*?<svg[^>]*>", "", icon, flags=re.S).rsplit("</svg>", 1)[0]


def icon_at(cx, cy, size, halo=True):
    h = f'<circle cx="{cx}" cy="{cy}" r="{size * 0.42:.0f}" fill="rgba(242,183,83,0.35)" filter="url(#halo)"/>' if halo else ""
    return (h + f'<svg x="{cx - size / 2:.0f}" y="{cy - size / 2:.0f}" width="{size}" height="{size}" viewBox="0 0 250 250" '
            f'shape-rendering="crispEdges">{icon_body}</svg>')


DEFS = f"""
<defs>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" stitchTiles="stitch"/>
    <feColorMatrix type="saturate" values="0"/>
  </filter>
  <filter id="glow" x="-20%" y="-40%" width="140%" height="180%">
    <feGaussianBlur stdDeviation="5" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="halo" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="34"/></filter>
  <filter id="dotglow" x="-200%" y="-200%" width="500%" height="500%">
    <feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <pattern id="grid" width="56" height="56" patternUnits="userSpaceOnUse">
    <path d="M56 0H0V56" fill="none" stroke="rgba(150,180,255,0.1)" stroke-width="1"/>
  </pattern>
  <radialGradient id="fade" cx="0.5" cy="0.45" r="0.75">
    <stop offset="0.35" stop-color="#fff"/><stop offset="1" stop-color="#000"/>
  </radialGradient>
  <mask id="gridmask"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
  <radialGradient id="bluelight" cx="0.3" cy="-0.18" r="0.62" gradientTransform="scale(1 1.9)">
    <stop offset="0" stop-color="rgba(60,110,255,0.5)"/><stop offset="1" stop-color="rgba(60,110,255,0)"/>
  </radialGradient>
  <radialGradient id="cyanlight" cx="1.02" cy="1.05" r="0.6">
    <stop offset="0" stop-color="rgba(76,201,240,0.12)"/><stop offset="1" stop-color="rgba(76,201,240,0)"/>
  </radialGradient>
  <linearGradient id="band" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="rgba(122,168,255,0.0)"/><stop offset="1" stop-color="rgba(122,168,255,0.12)"/>
  </linearGradient>
  <pattern id="scanlines" width="3" height="3" patternUnits="userSpaceOnUse">
    <rect width="3" height="1" fill="rgba(0,0,0,0.28)"/>
  </pattern>
</defs>"""


def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{DEFS}{body}</svg>'


def back(hollow, band_y, hx=-30, hy=650, hsize=420):
    return f"""
<rect width="{W}" height="{H}" fill="{BG}"/>
<rect width="{W}" height="{H}" fill="url(#bluelight)"/>
<rect width="{W}" height="{H}" fill="url(#cyanlight)"/>
<rect width="{W}" height="{H}" fill="url(#grid)" mask="url(#gridmask)"/>
<rect y="{band_y - 90}" width="{W}" height="90" fill="url(#band)"/>
<rect y="{band_y}" width="{W}" height="1" fill="rgba(122,168,255,0.35)"/>
<text x="{hx}" y="{hy}" font-family="{PIXEL}" font-size="{hsize}" fill="none"
      stroke="rgba(122,168,255,0.24)" stroke-width="2">{esc(hollow)}</text>"""


FINISH = (f'<rect width="{W}" height="{H}" fill="url(#scanlines)" opacity="0.5"/>'
          f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity="0.06"/>')


def pixel_name(text, x, y, size):
    nf = f'font-family="{PIXEL}" font-size="{size}"'
    return (f'<text x="{x - 3}" y="{y}" {nf} fill="{MAGENTA}" opacity="0.35">{esc(text)}</text>'
            f'<text x="{x + 3}" y="{y}" {nf} fill="{CYAN}" opacity="0.45">{esc(text)}</text>'
            f'<text x="{x}" y="{y}" {nf} fill="{GOLD}" filter="url(#glow)">{esc(text)}</text>')


def capsule(x, y, text):
    cw = 24 + 0.6 * READ * len(text) + 24
    return (f'<rect x="{x}" y="{y}" width="{cw:.0f}" height="42" rx="21" fill="rgba(255,255,255,0.03)" stroke="rgba(255,255,255,0.12)"/>'
            f'<circle cx="{x + 22}" cy="{y + 21}" r="4.5" fill="{ACCENT}" filter="url(#dotglow)"/>'
            f'<text x="{x + 38}" y="{y + 28}" font-family="{MONO}" font-size="{READ}" fill="{MUTED}">{esc(text)}</text>')


def url_line(x, y):
    return (f'<text xml:space="preserve" x="{x}" y="{y}" font-family="{MONO}" font-size="{READ}" fill="{MUTED}" letter-spacing="1">'
            f'GITHUB.COM/{OWNER.upper()}/<tspan fill="{FG}">{APP.upper()}</tspan>'
            f'<tspan fill="{ACCENT}">  {VERSION}</tspan></text>')


def render(name, layers, screen=None, apart=False):
    """layers: list of svg bodies, bottom to top; screen: (png, corners) tipped in between the first and the rest.
    apart: each layer its own png (name-0, name-1, ...; transparent but the first), not put together."""
    LAYERS.mkdir(parents=True, exist_ok=True)
    pngs = []
    for i, body in enumerate(layers):
        f = LAYERS / f"{name}-{i}.svg"
        f.write_text(svg(body), encoding="utf-8")
        run("rsvg-convert", "-w", str(int(W * S)), "-h", str(int(H * S)), str(f), "-o", str(f.with_suffix(".png")))
        pngs.append(str(f.with_suffix(".png")))
    out = OUT / f"{name}.png"
    if apart:
        for i, p in enumerate(pngs):
            run("magick", p, str(OUT / f"{name}-{i}.png"))
            print((OUT / f"{name}-{i}.png").relative_to(B))
        return
    if screen:
        shot, corners, sw, sh = screen
        tipped, light = LAYERS / f"{name}-tipped.png", LAYERS / f"{name}-light.png"
        run("magick", str(shot), "-resize", f"{sw}x{sh}!", "-bordercolor", ACCENT, "-border", "2", "-resize", f"{sw}x{sh}!",
            "-alpha", "set", "-virtual-pixel", "transparent", "-define", f"distort:viewport={int(W * S)}x{int(H * S)}+0+0",
            "-distort", "Perspective", corners, str(tipped))
        run("magick", str(tipped), "-alpha", "extract", "-background", GOLD, "-alpha", "shape",
            "-blur", f"0x{48 * S:.0f}", "-channel", "A", "-evaluate", "multiply", "0.45", "+channel", str(light))
        run("magick", pngs[0], str(light), "-composite", str(tipped), "-composite", *sum(([p, "-composite"] for p in pngs[1:]), []), str(out))
    else:
        run("magick", pngs[0], *sum(([p, "-composite"] for p in pngs[1:]), []), str(out))
    print(out.relative_to(B))


def title_card(take, at):
    shot = LAYERS / "shot.png"
    LAYERS.mkdir(parents=True, exist_ok=True)
    run("ffmpeg", "-v", "error", "-y", "-ss", str(at), "-i", str(take), "-frames:v", "1", "-vf", f"scale={FILM_W}:{TAKE_H},crop={FILM_W - 40}:{TAKE_H - 40}:20:20", str(shot))
    dy = 40  # the social preview is 640 high; the film's frame is 720
    name_x, name_size = 206, 122
    w = width(APP, PIXEL_FILE, name_size)
    if name_x + w > LEFT_END - 20:
        name_size = max(64, int(name_size * (LEFT_END - 20 - name_x) / w))
    front = f"""
{capsule(64, 84 + dy, "terminu family")}
<text x="68" y="{186 + dy}" font-family="{MONO}" font-size="28" fill="{FAINT}">~ <tspan fill="{ACCENT}">$</tspan> <tspan fill="{FG}">{APP}</tspan><tspan fill="{ACCENT}"> █</tspan></text>
{icon_at(127, 296 + dy, 125)}
{pixel_name(APP, name_x, 340 + dy, name_size)}
<text x="68" y="{424 + dy}" font-family="{MONO}" font-size="27" fill="{FG}">{esc(TAGLINE)}</text>
{url_line(68, 540 + dy)}"""
    sw, sh = round(960 * S), round(591 * S)
    c = lambda x, y: f"{x * S:.0f},{(y + dy) * S:.0f}"
    corners = f"0,0 {c(575, 40)}  {sw},0 {c(1535, 2)}  0,{sh} {c(590, 631)}  {sw},{sh} {c(1552, 645)}"
    render("title", [back(APP, 470 + dy, hy=610 + dy), front, FINISH], (shot, corners, sw, sh))


def chapter_card(ch):
    """CHAPTER n; the title, a claim, with its key word in gold; a grey line of what the chapter shows; the number large
    and faint behind. The family's dark ground and nothing else: no glow, grid or scanlines (vorge 2026-12-10)."""
    n, title, key, sub = ch["id"], ch["title"], ch["key"], ch["sub"]
    if key not in title:
        sys.exit(f"chapter {n}: its key word {key!r} is not in its title {title!r}")
    size = 54
    while size > 36 and width(title, MONO_BOLD_FILE, size) > W - 140:
        size -= 1
    ss = 26
    while ss > READ and width(sub, MONO_FILE, ss) > W - 140:
        ss -= 1
    before, after = title.split(key, 1)
    y_title = 330 + size * 0.8
    number = f"""
<rect width="{W}" height="{H}" fill="{BG}"/>
<text x="{W - 60}" y="{H - 70}" text-anchor="end" font-family="{MONO}" font-weight="bold" font-size="520"
      fill="rgba(122,168,255,0.07)">{esc(n)}</text>
<text x="70" y="290" font-family="{MONO}" font-size="{READ + 1}" fill="{ACCENT}" letter-spacing="6">CHAPTER {esc(n)}</text>"""
    head = f"""
<text xml:space="preserve" x="70" y="{y_title:.0f}" font-family="{MONO}" font-weight="bold" font-size="{size}" fill="{FG}">{esc(before)}<tspan fill="{GOLD}">{esc(key)}</tspan>{esc(after)}</text>"""
    line = f"""
<text x="70" y="{y_title + 30 + ss:.0f}" font-family="{MONO}" font-size="{ss}" fill="{MUTED}">{esc(sub)}</text>"""
    render(f"chapter-{n}", [number, head, line], apart=True)


def thumb_card(take, at, lines):
    """Frame 0 of the film and the YouTube thumbnail: the app's start screen, dimmed, and two big lines in the take's own
    font, one white and one gold (vorge 2026-12-10). The lines are cues.json's thumbnail."""
    shot = LAYERS / "thumb-shot.png"
    run("ffmpeg", "-v", "error", "-y", "-ss", str(at), "-i", str(take), "-frames:v", "1", "-vf",
        f"scale=-2:{int(H * S)},crop={int(W * S)}:{int(H * S)}", str(shot))  # the take is a little wider: its sides cut
    size = 104
    while size > 60 and max(width(t, MONO_BOLD_FILE, size) for t in lines) > W - 150:
        size -= 2
    y1 = H / 2 - 18
    front = f"""
<rect width="{W}" height="{H}" fill="rgba(5,6,10,0.72)"/>
<rect y="{y1 - size - 40}" width="{W}" height="{2 * size + 120}" fill="rgba(5,6,10,0.55)"/>
<text x="{W / 2}" y="{y1:.0f}" text-anchor="middle" font-family="{MONO}" font-weight="bold" font-size="{size}" fill="{FG}">{esc(lines[0])}</text>
<text x="{W / 2}" y="{y1 + size * 1.18:.0f}" text-anchor="middle" font-family="{MONO}" font-weight="bold" font-size="{size}" fill="{GOLD}">{esc(lines[1])}</text>"""
    LAYERS.mkdir(parents=True, exist_ok=True)
    f = LAYERS / "thumb-front.svg"
    f.write_text(svg(front), encoding="utf-8")
    run("rsvg-convert", "-w", str(int(W * S)), "-h", str(int(H * S)), str(f), "-o", str(f.with_suffix(".png")))
    run("magick", str(shot), str(f.with_suffix(".png")), "-composite", str(OUT / "thumb.png"))
    cfg.OUT.mkdir(exist_ok=True)
    run("magick", str(OUT / "thumb.png"), "-resize", "1280x720!", str(cfg.OUT / "thumbnail.png"))
    print((OUT / "thumb.png").relative_to(B), "out/thumbnail.png")


def install_card():
    """The product's install groups that go on the card (handoff.json product install, card: true), each its name, its
    platforms and its lines; above them the cues' install_card note, if there is one (its box named by its part)."""
    rows = [(g["name"].upper(), ", ".join(g["platforms"]), g["lines"]) for g in P["install"] if g.get("card")]
    ic = CUES.get("install_card")
    longest = max((l for _, _, ls in rows for l in ls), key=len)
    cmd = 22
    while cmd > 14 and width("$ " + longest, MONO_FILE, cmd) > W - 150:
        cmd -= 1
    body, y, parts = [], 268, {}
    # the commands sit on a solid panel, one width for all three, so the hollow name and the grid behind them do not
    # run through the letters (user 2026-12-10, draft v5: 「指令的地方應該放純色背景」)
    right = 70 + max(width("$ " + l, MONO_FILE, cmd) for _, _, ls in rows for l in ls) * 1.02 + 14
    for label, where, lines in rows:
        top = y - READ - 8
        body.append(f'<text xml:space="preserve" x="70" y="{y}" font-family="{MONO}" font-size="{READ}" fill="{ACCENT}" letter-spacing="3">{label}'
                    f'<tspan fill="{MUTED}" letter-spacing="1">   {esc(where)}</tspan></text>')
        y += cmd + 22
        p0 = y - 0.8 * cmd - 10
        p1 = y + (len(lines) - 1) * (cmd + 12) + 0.3 * cmd + 10
        body.append(f'<rect x="58" y="{p0:.1f}" width="{right - 58:.1f}" height="{p1 - p0:.1f}" rx="6" fill="#0b0e16" '
                    f'stroke="{ACCENT}" stroke-opacity="0.22" stroke-width="1"/>')
        for line in lines:
            body.append(f'<text xml:space="preserve" x="70" y="{y}" font-family="{MONO}" font-size="{cmd}" fill="{FG}"><tspan fill="{ACCENT}">$ </tspan>{esc(line)}</text>')
            y += cmd + 12
        parts[label.lower()] = [50 * S, top * S, (right + 8 - 50) * S, (p1 + 6 - top) * S]
        y += 34
    note = f'<text x="70" y="230" font-family="{MONO}" font-size="24" fill="{MUTED}">{esc(ic["note"])}</text>' if ic else ""
    front = f"""
{icon_at(112, 140, 92)}
{pixel_name(APP, 178, 172, 86)}
{note}
{''.join(body)}
<text x="70" y="{y - 6}" font-family="{MONO}" font-size="{READ}" fill="{MUTED}">{esc(P.get("requirements", ""))}</text>
{url_line(70, 680)}"""
    if ic:
        # the width from the font's advance (a mono font: 0.6 em a letter); magick's label came out a letter short and
        # the box cut the full stop (vorge 2026-12-10, draft v7)
        parts[ic["part"]] = [56 * S, (230 - 24 - 6) * S, (len(ic["note"]) * 24 * 0.6 + 28) * S, 38 * S]
    render("install", [back(APP, 600, hy=700), front, FINISH])
    (OUT / "install.json").write_text(json.dumps({k: [round(v, 1) for v in r] for k, r in parts.items()}, indent=1))


def main(take, at):
    """take: the take's mp4; at: a time in it with a full screen (a float)."""
    OUT.mkdir(parents=True, exist_ok=True)
    title_card(take, at)
    thumb_card(take, at, CUES["thumbnail"])
    carded = {c["chapter"] for c in CUES["cues"] if c.get("card") == "chapter"}  # the chapters with a chapter card
    for ch in CUES["chapters"]:
        if ch["id"] in carded:
            chapter_card(ch)
    install_card()
