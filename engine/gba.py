"""gba: the handheld-RPG pixel finish for sky+ shorts, on by default since 2026-12-04.

Samin, 2026-12-04, with a GBA-era top-down town as the reference: "make the claude and the sky and the grass and everything
have this kind of feel ... make sure it follows this 8-bit kind of feel for all the animations and everything".

What it changes (the timeline, the moves and the layout stay as they are):
- The guide and every pixel prop get a one-pixel dark outline, a highlight on top edges and a shade on the bottom/right
  edges, and the eyes a small glint, so he reads like a handheld sprite instead of a flat silhouette (`svg`, `blk`).
- The sky is the handheld's light blue in stepped bands, with puffy outlined clouds (`CLOUD_SVG`, swapped into sky.py).
- The world: round shaded trees and small tiled-roof houses along the back (`backdrop()`), flowers on the grass edge, and
  a ground of tall-grass tiles under a bright grass lip (`GROUND`).
- Cards, titles and captions become handheld dialog boxes: white, a dark slate border, a light blue inner border,
  slate text with a pale drop shadow; captions in the pixel font (Jersey 15).
Colours are sampled from the reference (mint and teal grass, #385000 tree outline, slate #404868 outlines, red roofs).
Original tiles only: no game's logos, buildings or characters.

A short gets it through plus.prep (spec.GBA = False turns it off). A short that builds pixel markup at import time
imports `svg` and `blk` from here, not from sky/plus, so its HUD sprites are outlined too.
"""
from urllib.parse import quote
from sprites import PAL

# ── palette (sampled from the reference, 2026-12-04) ──
C = dict(
    out="#5a2414", light="#f2a37f", dark="#b2553a",          # the guide: outline, top highlight, bottom/right shade
    slate="#404868", slate2="#606078", mist="#b8c8e0", mist2="#98b0d8", white="#f8f8f8", tshadow="#d0d0c8",
    sky1="#60a8e8", sky2="#70b8f0", sky3="#98c8f0", sky4="#b8d8f0",
    leafK="#385000", leafL="#b0f880", leafM="#80c060", leafD="#388830", leafT="#18a068",
    grass="#70c0a0", grassL="#a0d0c0", tuft="#40b080", tuftD="#18a068",
    trunk="#685858", trunkD="#403830",
    roof="#c84050", roofL="#e8707a", roofD="#983040", wall="#e8e0c8", wallD="#c8b078", win="#98c8f0", door="#b88870",
    rose="#c84050", sun="#f8e078", petal="#f8f8f8",
)
SOLID_SKIP = set(".")


def _grid(rows):
    w = max(len(r) for r in rows)
    return [list(r.ljust(w, ".")) for r in rows]


def shade(rows):
    """Pad a pixel grid by one cell and draw it the handheld way: 'K' outline round every solid cell, body cells ('#')
    split into 'L' (top edge), '#' and 'D' (bottom or right edge). Other colours keep their cell."""
    g = _grid(rows); h, w = len(g), len(g[0])
    P = [["."] * (w + 2) for _ in range(h + 2)]
    for r in range(h):
        for c in range(w): P[r + 1][c + 1] = g[r][c]
    solid = lambda r, c: 0 <= r < h + 2 and 0 <= c < w + 2 and P[r][c] not in SOLID_SKIP and P[r][c] != "K"
    body = lambda r, c: 0 <= r < h + 2 and 0 <= c < w + 2 and P[r][c] in "#LD"
    out = [row[:] for row in P]
    for r in range(h + 2):
        for c in range(w + 2):
            if P[r][c] == "#":
                if not body(r - 1, c): out[r][c] = "L"
                elif not body(r + 1, c) or not body(r, c + 1): out[r][c] = "D"
            elif P[r][c] == "." and any(solid(r + dr, c + dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                out[r][c] = "K"
    return ["".join(r) for r in out]


GPAL = dict(PAL, K=C["out"], L=C["light"], D=C["dark"])


def _rects(rows, px, pal, glint=True):
    s = []
    has_w = any("W" in r for r in rows)
    for r, line in enumerate(rows):
        for c, ch in enumerate(line):
            if ch in pal:
                s.append(f'<rect x="{c*px}" y="{r*px}" width="{px}" height="{px}" fill="{pal[ch]}"/>')
            if ch == "e" and glint and not has_w and (r == 0 or rows[r - 1][c] != "e"):
                g = max(2, round(px * 0.38))
                s.append(f'<rect x="{c*px + 1}" y="{r*px + 1}" width="{g}" height="{g}" fill="#ffffff"/>')
    return "".join(s)


def svg(rows, px=15, cls="", ident=""):
    """sky.svg with the handheld finish: a grid with body cells ('#') comes back outlined and shaded, one cell wider on
    every side and pulled left by one cell so the body stays where it was (the bottom outline is the sole he stands on).
    Grids without '#' (dust, shadow) are drawn as they are."""
    if not any("#" in r for r in rows):
        w, h = max(len(r) for r in rows) * px, len(rows) * px
        return f'<svg {ident} class="{cls}" width="{w}" height="{h}" shape-rendering="crispEdges">{_rects(rows, px, GPAL, False)}</svg>'
    g = shade(rows)
    w, h = len(g[0]) * px, len(g) * px
    st = f"margin-left:-{px}px;"
    if 'style="' in ident: ident = ident.replace('style="', 'style="' + st, 1)
    else: ident = (ident + f' style="{st}"').strip()
    return f'<svg {ident} class="{cls}" width="{w}" height="{h}" shape-rendering="crispEdges">{_rects(g, px, GPAL)}</svg>'


def blk(rows, px=12):
    """sky.blk with a one-pixel dark outline (books, levers, stars): fills its box like before."""
    g = _grid(rows); h, w = len(g), len(g[0])
    P = [["."] * (w + 2) for _ in range(h + 2)]
    for r in range(h):
        for c in range(w): P[r + 1][c + 1] = g[r][c]
    for r in range(h + 2):
        for c in range(w + 2):
            if P[r][c] == "." and any(0 <= r + a < h + 2 and 0 <= c + b < w + 2 and P[r + a][c + b] not in ".K"
                                      for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                P[r][c] = "K"
    rows2 = ["".join(r) for r in P]
    pal = dict(PAL, K=C["slate"])
    W, H = len(rows2[0]) * px, len(rows2) * px
    return (f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="none" style="width:100%;height:100%;display:block" '
            f'shape-rendering="crispEdges">{_rects(rows2, px, pal, False)}</svg>')


def art(rows, pal, px, style=""):
    """Free pixel art (trees, houses, flowers) as an inline SVG."""
    w, h = max(len(r) for r in rows) * px, len(rows) * px
    rects = "".join(f'<rect x="{c*px}" y="{r*px}" width="{px}" height="{px}" fill="{pal[ch]}"/>'
                    for r, line in enumerate(rows) for c, ch in enumerate(line) if ch in pal)
    return f'<svg width="{w}" height="{h}" style="{style}" shape-rendering="crispEdges">{rects}</svg>', w, h


def uri(rows, pal, px):
    s, w, h = art(rows, pal, px)
    s = s.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
    # single quotes: the result goes inside a style="..." attribute (quote() escapes any ' in the SVG)
    return f"url('data:image/svg+xml,{quote(s)}')", w, h


# ── the world's tiles ──
CLOUD = ["......KKKK..........",
         "....KKwwwwKK.KKK....",
         "...KwwwwwwwwKwwwK...",
         "..KwwwwwwwwwwwwwwK..",
         ".KKwwwwwwwwwwwwwwwK.",
         "KwwwwwwwwwwwwwwwwssK",
         "KwwwwwwwwwwwwwwwsssK",
         ".KsswwwwwsswwwwssssK",
         "..KKssssssssssssssK.",
         "....KKKKKKKKKKKKKK.."]
CLOUD_PAL = {"K": C["mist2"], "w": C["white"], "s": C["mist"]}
_cs, _cw, _ch = art(CLOUD, CLOUD_PAL, 9)
CLOUD_SVG = _cs.replace('style=""', "")         # 180 x 90, swapped in for sky.CLOUD_SVG (168 x 72 boxes scale it)

TREE = ["......KKKKKK......",
        "....KKLLLLMMKK....",
        "...KLLLLMMMMMMK...",
        "..KLLLMMMMMMMDDK..",
        ".KLLLMMMMMMMMMDDK.",
        ".KLLMMMMLLMMMMDDK.",
        "KLLMMMMLLLMMMMMDDK",
        "KLMMMMMMMMMMMMDDDK",
        "KMMMMMMMMMMMMDDDDK",
        "KMMMMMMMMMMMDDDDDK",
        ".KMMMMMMMMMDDDDDK.",
        ".KDMMMMMMDDDDDDTK.",
        "..KDDDDDDDDDDDTK..",
        "...KKTDDDDDDTKK...",
        ".....KKKKKKKK.....",
        "......KbbbbK......",
        "......KbbbdK......",
        ".....KKbbbdKK.....",
        "....KbbbbbbddK...."]
TREE_PAL = {"K": C["leafK"], "L": C["leafL"], "M": C["leafM"], "D": C["leafD"], "T": C["leafT"], "b": C["trunk"], "d": C["trunkD"]}

HOUSE = ["........KKKKKKKKKKKK........",
         "......KKrrrrrrrrrrrrKK......",
         ".....KrRRrrrrrrrrrrrrrK.....",
         "....KrRRrrrrrrrrrrrrrrrK....",
         "...KrrrrrrrrrrrrrrrrrrrrK...",
         "..KddddddddddddddddddddddK..",
         ".KrrrrrrrrrrrrrrrrrrrrrrrrK.",
         "KddddddddddddddddddddddddddK",
         "KKKKKKKKKKKKKKKKKKKKKKKKKKKK",
         ".KwwwwwwwwwwwwwwwwwwwwwwwwK.",
         ".KwKKKKKwwwwwwwwwwwKKKKKwwK.",
         ".KwKgbbKwwwwKKKKwwwKgbbKwwK.",
         ".KwKbbbKwwwwKoooKwwKbbbKwwK.",
         ".KwKKKKKwwwwKoooKwwKKKKKwwK.",
         ".KwwwwwwwwwwKoyoKwwwwwwwwwK.",
         ".KWWWWWWWWWWKoooKWWWWWWWWWK.",
         ".KWWWWWWWWWWKoooKWWWWWWWWWK.",
         ".KKKKKKKKKKKKKKKKKKKKKKKKKK."]
HOUSE_PAL = {"K": C["slate"], "r": C["roof"], "R": C["roofL"], "d": C["roofD"], "w": C["wall"], "W": C["wallD"],
             "g": C["white"], "b": C["win"], "o": C["door"], "y": C["sun"]}
HOUSE_BLUE = dict(HOUSE_PAL, r="#4870a8", R="#70b8f0", d="#404868")

FLOWER = [".p.", "pyp", ".p.", ".g."]
FLOWER_R = {"p": C["rose"], "y": C["sun"], "g": C["leafD"]}
FLOWER_Y = {"p": C["sun"], "y": C["roof"], "g": C["leafD"]}

TALL = ["................",
        "..t.......t.....",
        ".tTt.....tTt....",
        ".tTt..t..tTt..t.",
        "tTTTt.Tt.TTTt.Tt",
        "................",
        "......t.......t.",
        ".....tTt.....tTt",
        "..t..tTt..t..tTt",
        ".Tt.tTTTt.Tt.TTT",
        "................",
        "................"]
TALL_PAL = {"t": C["grassL"], "T": C["tuft"]}


def ground_css(top, height, width, left=0):
    """The ground: a bright grass lip with a dark edge, then tall-grass tiles on teal. CSS for one div."""
    tile, tw, th = uri(TALL, TALL_PAL, 6)
    return (f"position:absolute;left:{left}px;top:{top}px;width:{width}px;height:{height}px;z-index:2;"
            f"background:linear-gradient({C['leafK']},{C['leafK']}) 0 0/100% 6px no-repeat,"
            f"linear-gradient({C['leafL']},{C['leafL']}) 0 6px/100% 10px no-repeat,"
            f"linear-gradient({C['leafM']},{C['leafM']}) 0 16px/100% 12px no-repeat,"
            f"linear-gradient({C['leafD']},{C['leafD']}) 0 28px/100% 6px no-repeat,"
            f"{tile} 0 34px/{tw}px {th}px repeat,{C['grass']}")


def backdrop(width, floor, dx=0, dy=0, every=560, seed=0):
    """Trees and houses along the back of a level, flowers on the grass lip. floor: the y his feet stand on (world px);
    dx/dy: the offset of the level's own box (a short whose #lvl starts at -200,-220 passes 200, 220). Parallax 0.5."""
    s = []
    tree, tw, th = art(TREE, TREE_PAL, 10)
    houses = [art(HOUSE, HOUSE_PAL, 9), art(HOUSE, HOUSE_BLUE, 9)]
    for i, x in enumerate(range(-200 + seed, width + 600, every)):
        if i % 3 == 1:
            hs, hw, hh = houses[(i // 3) % 2]
            s.append(f'<div class="pix" data-depth="0.5" style="left:{x + dx}px;top:{floor - hh + dy + 4}px;z-index:1">{hs}</div>')
            s.append(f'<div class="pix" data-depth="0.5" style="left:{x + hw + 20 + dx}px;top:{floor - th + dy + 4}px;z-index:1">{tree}</div>')
        else:
            k = 0.85 + (i % 2) * 0.25
            # the scale sits on an inner div: GSAP moves the outer one (parallax), never over a CSS transform
            s.append(f'<div class="pix" data-depth="0.5" style="left:{x + dx}px;top:{floor - th * k + dy + 4:.0f}px;z-index:1">'
                     f'<div style="transform:scale({k});transform-origin:0 0">{tree}</div></div>')
            s.append(f'<div class="pix" data-depth="0.5" style="left:{x + 210 + dx}px;top:{floor - th * 0.7 + dy + 4:.0f}px;z-index:0;opacity:.9">'
                     f'<div style="transform:scale(0.7);transform-origin:0 0">{tree}</div></div>')
    fl = [art(FLOWER, FLOWER_R, 8)[0], art(FLOWER, FLOWER_Y, 8)[0]]
    for i, x in enumerate(range(40 + seed, width + 400, 170)):
        s.append(f'<div class="pix" style="left:{x + dx + (i * 37) % 60}px;top:{floor + dy - 26}px;z-index:3">{fl[i % 2]}</div>')
    return "".join(s)


# ── the presenter as a sprite, working next to the guide [Samin, 2026-12-04: "an 8-bit version of me animated and
# collaborating alongside the Claude mascot"]. Front-facing chibi: dark quiff, tan skin, black tee, dark jeans.
SAM_PAL = {"H": "#2b2220", "h": "#4a3a34", "F": "#d79a6e", "f": "#b27650", "E": "#191919", "M": "#8a4636",
           "T": "#23232b", "t": "#3c3c4a", "P": "#3b4a6b", "p": "#2c3852", "Q": "#191919", "W": "#ffffff"}
_HEAD = ["....HHhHHH....", "...HHHHHhHHH..", "..HHHHHHHHHH..", "..HHFFFFFFHH..", "..HFFFFFFFFH..",
         "..FWEFFFFWEF..", "..FFEFFFFFEF..", "..fFFFFFFFFf..", "...FFFMMFFF...", "....ffffff...."]
SAM = {
 "idle": _HEAD + ["..TTTTTTTTTT..", ".TtTTTTTTTTtT.", "FTtTTTTTTTTtTF", "FTTTTTTTTTTTTF", "F.TTTTTTTTTT.F",
                  "..TTTTTTTTTT..", "..PPPPPPPPPP..", "..PPPp..pPPP..", "..PPp....pPP..", "..QQQ....QQQ.."],
 "walk": _HEAD + ["..TTTTTTTTTT..", ".TtTTTTTTTTtT.", "FTtTTTTTTTTtTF", ".FTTTTTTTTTTF.", "..TTTTTTTTTT..",
                  "..TTTTTTTTTT..", "..PPPPPPPPPP..", ".PPPp....pPP..", "PPp.......pPP.", "QQQ........QQQ"],
 "wave": ["............FF", "............FF"] + _HEAD + ["..TTTTTTTTTTFF", ".TtTTTTTTTTtT.", "FTtTTTTTTTTtT.",
          "FTTTTTTTTTTTT.", "F.TTTTTTTTTT..", "..TTTTTTTTTT..", "..PPPPPPPPPP..", "..PPPp..pPPP..", "..PPp....pPP..",
          "..QQQ....QQQ.."],
 "point": _HEAD + ["..TTTTTTTTTT....", ".TtTTTTTTTTTTTFF", "FTtTTTTTTTTT....", "FTTTTTTTTTTT....",
                   "F.TTTTTTTTTT....", "..TTTTTTTTTT....", "..PPPPPPPPPP....", "..PPPp..pPPP....", "..PPp....pPP....",
                   "..QQQ....QQQ...."],
 "up": ["FF..........FF", "FF..........FF", ".T..........T."] + _HEAD + ["TTTTTTTTTTTTTT", ".TtTTTTTTTTtT.",
        "..TTTTTTTTTT..", "..TTTTTTTTTT..", "..TTTTTTTTTT..", "..PPPPPPPPPP..", "..PPPp..pPPP..", "..PPp....pPP..",
        "..QQQ....QQQ.."],
 "jump": ["FF..........FF", ".T..........T."] + _HEAD + ["TTTTTTTTTTTTTT", ".TtTTTTTTTTtT.", "..TTTTTTTTTT..",
          "..TTTTTTTTTT..", "..PPPPPPPPPP..", "..PPPPPPPPPP..", "..QQQ....QQQ.."],
 "shrug": _HEAD + ["F.TTTTTTTTTT.F", "FTTTTTTTTTTTTF", ".TtTTTTTTTTtT.", "..TTTTTTTTTT..", "..TTTTTTTTTT..",
                   "..TTTTTTTTTT..", "..PPPPPPPPPP..", "..PPPp..pPPP..", "..PPp....pPP..", "..QQQ....QQQ.."],
 # sitting on an edge, legs over it: place him 30 px below the edge so the seat is on it
 "sit": _HEAD + ["..TTTTTTTTTT..", ".TtTTTTTTTTtT.", "FTtTTTTTTTTtTF", "F.TTTTTTTTTT.F", "..PPPPPPPPPP..",
                 "..PPP....PPP..", "..PP......PP..", "..QQ......QQ.."],
 "type": _HEAD + ["..TTTTTTTTTT..", ".TtTTTTTTTTtT.", ".TtTTTTTTTTtT.", "FFFTTTTTTTTFFF", "..TTTTTTTTTT..",
                  "..TTTTTTTTTT..", "..PPPPPPPPPP..", "..PPPp..pPPP..", "..PPp....pPP..", "..QQQ....QQQ.."],
}


def sam_svg(rows, px, ident):
    """The presenter sprite: outlined (slate, one cell), no body shading (his own palette carries it)."""
    g = _grid(rows); h, w = len(g), len(g[0])
    P = [["."] * (w + 2) for _ in range(h + 2)]
    for r in range(h):
        for c in range(w): P[r + 1][c + 1] = g[r][c]
    for r in range(h + 2):
        for c in range(w + 2):
            if P[r][c] == "." and any(0 <= r + a < h + 2 and 0 <= c + b < w + 2 and P[r + a][c + b] not in ".K"
                                      for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                P[r][c] = "K"
    rows2 = ["".join(r) for r in P]
    pal = dict(SAM_PAL, K="#1c1a24")
    W_, H_ = len(rows2[0]) * px, len(rows2) * px
    rects = "".join(f'<rect x="{c*px}" y="{r*px}" width="{px}" height="{px}" fill="{pal[ch]}"/>'
                    for r, line in enumerate(rows2) for c, ch in enumerate(line) if ch in pal)
    return f'<svg {ident} class="spose" width="{W_}" height="{H_}" style="margin-left:-{px}px" shape-rendering="crispEdges">{rects}</svg>'


def sam_stage(px=10):
    """Markup for the presenter sprite (#sam, poses #s-<name>, idle shown); put it in the spec's STAGE (world space)."""
    return ('<div id="sam" style="position:absolute;left:0;top:0;width:0;height:0;z-index:29">'
            + "".join(sam_svg(SAM[k], px, f'id="s-{k}"') for k in SAM) + '</div>')


SAM_CSS = "#sam .spose{position:absolute;left:0;bottom:0;display:none}\n#sam #s-idle{display:block}\n"
# JS: spose(t, p) shows pose p; swalk(t0, t1) walk cycle; smove(t, d, x) stepped move; shop(t, x, feet) a hop
SAM_JS = r"""
function spose(t, p) { tl.set('#sam .spose', {display: 'none'}, t); tl.set('#s-' + p, {display: 'block'}, t); }
function swalk(t0, t1) { let k = 0; for (let t = t0; t < t1 - 0.001; t += 0.1) spose(t, (k++ % 2) ? 'idle' : 'walk'); spose(t1, 'idle'); }
function smove(t, d, x) { tl.to('#sam', {x: x, duration: d, ease: 'steps(' + Math.max(2, Math.round(d * 15)) + ')'}, t); }
function sat(t, x, y, p) { tl.set('#sam', {x: x, y: y}, t); if (p) spose(t, p); }
function shop(t, x, feet) { spose(t, 'jump'); tl.to('#sam', {y: feet - 120, duration: 0.12, ease: 'steps(4)'}, t);
  tl.to('#sam', {x: x, duration: 0.24, ease: 'steps(6)'}, t); tl.to('#sam', {y: feet, duration: 0.12, ease: 'steps(4)'}, t + 0.12); spose(t + 0.24, 'up'); }
"""

SKY_BANDS =f"linear-gradient(180deg,{C['sky1']} 0 26%,{C['sky2']} 26% 52%,{C['sky3']} 52% 70%,{C['sky4']} 70%)"

CSS = f"""
/* ── gba: handheld dialog boxes, text and sky (gba.py) ── */
.top,.scn{{background:{C['sky2']} !important;background-image:{SKY_BANDS} !important}}
.cd,.vc,.tl10,.lane{{border:6px solid {C['white']} !important;outline:5px solid {C['slate']} !important;
  box-shadow:10px 10px 0 rgba(64,72,104,.45),inset 0 0 0 4px {C['mist']} !important}}
.cd,.lane{{background-color:{C['white']} !important;color:{C['slate']} !important}}
h1,.cloudbox{{color:{C['slate']} !important;background:{C['white']} !important;border-bottom:12px solid {C['mist']} !important;
  text-shadow:4px 4px 0 {C['tshadow']};box-shadow:inset 0 0 0 6px {C['slate']},inset 0 0 0 12px {C['mist2']} !important}}
h1 span,.cloudbox span{{text-shadow:4px 4px 0 #f8c090}}
.chip{{box-shadow:4px 4px 0 {C['slate']} !important}}
.cap{{font:400 64px/1 'Jersey 15' !important;letter-spacing:.03em;color:{C['slate']} !important;background:{C['white']} !important;
  padding:12px 30px 10px !important;text-shadow:3px 3px 0 {C['tshadow']};
  box-shadow:inset 0 0 0 5px {C['slate']},inset 0 0 0 10px {C['mist']},6px 6px 0 rgba(64,72,104,.5) !important}}
.cap.keycap{{background:#e8531e !important;color:#fff !important;text-shadow:3px 3px 0 #983040;
  box-shadow:inset 0 0 0 5px {C['slate']},inset 0 0 0 10px #f08a5d,6px 6px 0 rgba(64,72,104,.5) !important}}
"""


def apply(sky_mod, plus_mod):
    """Swap the handheld finish into the sky engine for this build (called from plus.prep)."""
    sky_mod.svg = svg
    sky_mod.blk = blk
    sky_mod.CLOUD_SVG = CLOUD_SVG
    plus_mod.svg = svg
