"""OVERFLOW — Dynamic Full-Screen Sky+ Side-Scroller + Vignette Face Cut-Ins + Hyperedit Memes & Sound.
~75% full-screen 1080x1920 Pixel Claude World with continuous zoom-ins/outs & camera tracking;
~25% short full-screen face moments with cinematic vignette & dynamic zooms + 1 quick split-screen beat.
  python3 work/overflow-sky/v2/sky_dynamic/short.py stills ..."""
import json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[3]
sys.path.insert(0, str(REPO / "templates/ivory/build_kit/looks/sky"))
import plus  # noqa: E402,F401
from plus import main, frames, PROPS  # noqa: E402
import gba  # noqa: E402  handheld-RPG finish [Samin, 2026-12-04]
from gba import blk, svg  # noqa: E402  outlined + shaded sprites, also in the HUD built at import time
from sprites import BOOK, LEVER_UP, LEVER_DN  # noqa: E402

W = REPO / "work/overflow-sky"   # new.mjs writes the spec into work/<slug>/v2/sky_dynamic: set W = HERE.parents[1] there
NAME = "overflow-sky-dynamic"
# one CTA per export [Samin, Dec 4, 2026]: tools/finish.mjs cuts <slug>-ig (Instagram: "Comment WORD for the guide.") and
# <slug>-yt (YouTube: "Follow for more ...") from the take; the export is read from the work folder's name
VARIANT = "yt" if W.name.endswith("-yt") else "ig"
OUT = HERE
IMG = W / "img"
WORDS = W / "words.json"
FACE, VOICE = W / "assets/face_full.mp4", W / "assets/voice.m4a"
END = 43.6
BEATS = [0, 2.931, 8.942, 11.442, 14.1, 15.8, 21.597, 24.788, 30.712, 35.712, 39.221, 41.35]
POSES = None
BIG = [("up", "happy"), ("idle", "n"), ("pointup", "happy"), ("idle", "wide")]
BIGPX = 20
GHOSTS = ("dash", 4)
SOUNDS = []  # mixed via mix_hyperedit.mjs (trap-drop-2 + lib_* SFX + 6 memes + -14 LUFS static)

NAVY, SOFT, OR, GRN, RED = "#1d2b53", "#5b6890", "#e8531e", "#2d9c5a", "#d93b3b"
# Full-screen zones (1080x1920 each, floor at y=1480)
Z = {
    1: (0, 0),
    2: (1300, 0),
    3: (2600, 0),
    4: (3900, 0),
    5: (5200, 0),
    6: (6500, 0),
    7: (7800, 0),
}
WW = 9200
FLF = 1480

HILL = ["......gggggg......", "...gggggggggggg...", ".gggggggggggggggg.", "gggggggggggggggggg"]
STAR = PROPS["star"]
SPARK = PROPS["spark2"]
SWEAT = PROPS["sweat"]

L_H1 = "▸ HANDOFF.md → Model B"
L_H2 = "✓ task + files + context saved"
L_H3 = "✓ zero context lost · resuming"

MODELS = [
    ("ChatGPT",   "openai.png",        "FREE", 15.940),
    ("Gemini",    "gemini-color.png",  "FREE", 16.740),
    ("GLM",       "zhipu-color.png",   "FREE", 17.580),
    ("Kimi",      "kimi-color.png",    "FREE", 18.618),
    ("Grok",      "grok.png",          "FREE", 19.223),
    ("Mistral",   "mistral-color.png", "FREE", 19.560),
    ("Qwen",      "qwen-color.png",    "FREE", 20.180),
    ("+593 more", "openrouter.png",    "FREE", 20.640),
]

# His box (bottom right, outer edge incl. the 6 px white border) and the stretches it is on screen.
# finish.mjs reads both from box.json, which main writes beside this file.
BOX = (140, 1300, 940)           # left, top, right: centred [Samin, Dec 4]; it bleeds off the bottom
EDGE = BOX[1] - 6                # the top of the box outline: Claude and pixel Samin stand on it
PERCH_L, PERCH_R = BOX[0] + 10, BOX[2] - 180   # where each stands on the top edge, clear of his head
SHOWN = [(0, 1.26), (8.942, 10.40), (21.597, 23.40), (30.712, 31.95), (41.35, END)]
CAP_BOX_Y = 1010                 # captions sit between the scene and the box while he is shown
CTA_WORD = "OVERFLOW"            # the comment word of CTA 1 (new.mjs prints it; it is the Gumroad permalink too)
HANDLE = "@samin_yasar12"        # his Instagram handle on the CTA 2 follow card

CSS = f"""
/* His face is never full screen [Samin, 2026-12-04]: the page hides the video and finish.mjs draws him into #pbox
   afterwards (his room inside the box, his cut-out hair over the box's top line), like the Cloudflare reel. */
#face{{visibility:hidden !important}}
#pbox{{position:absolute;left:{BOX[0]}px;top:{BOX[1]}px;width:{BOX[2] - BOX[0]}px;height:{1920 - BOX[1] + 40}px;opacity:0;z-index:30;
  border:6px solid #f8f8f8;outline:6px solid #404868;box-shadow:12px 12px 0 rgba(64,72,104,.45);background:#c8c0b0}}
#pbox .hd{{position:absolute;width:22px;height:22px;background:#f8f8f8;border:5px solid #404868}}
.top{{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;z-index:2;background:transparent !important;background-image:none !important}}
#shk,#cam{{position:absolute;left:0;top:0;width:1080px;height:1920px !important}}
#hud{{position:absolute;left:0;top:0;width:1080px;height:1920px !important;z-index:40;pointer-events:none}}
#lvl{{right:auto !important;bottom:auto !important;left:-200px !important;top:-220px !important;width:{WW + 400}px;height:2360px !important;
  background:#70b8f0 !important;
  background-image:linear-gradient(180deg,#60a8e8 0 24%,#70b8f0 24% 46%,#98c8f0 46% 62%,#b8d8f0 62% 74%,#70c0a0 74%) !important}}
.zone{{position:absolute;width:1080px;height:1920px;z-index:3}}
h1{{top:190px !important}}
.ctr{{position:absolute;left:0;right:0;text-align:center}}
.ctr > *{{display:inline-block}}
#hud .ctr .cloudbox{{position:relative !important}}
.lbl{{position:absolute;font:700 25px 'JetBrains Mono';color:{SOFT};letter-spacing:.06em}}
.pix{{position:absolute}}
.cloudp{{position:absolute}}
/* Cinematic vignette for full-screen face beats */
#vig{{position:absolute;inset:0;width:1080px;height:1920px;opacity:0;pointer-events:none;z-index:5;
  background:radial-gradient(ellipse 66% 54% at 50% 41%, rgba(0,0,0,0) 34%, rgba(8,12,24,.45) 70%, rgba(4,6,14,.88) 100%)}}
.face-overlay{{position:absolute;inset:0;width:1080px;height:1920px;opacity:0;z-index:20}}
.mini-ledge{{position:absolute;height:40px;border:5px solid #385000;box-shadow:6px 6px 0 rgba(10,14,26,.55);
  background:linear-gradient(#b0f880,#b0f880) 0 0/100% 8px no-repeat,linear-gradient(#80c060,#80c060) 0 8px/100% 8px no-repeat,
    linear-gradient(#388830,#388830) 0 16px/100% 4px no-repeat,#70c0a0}}
/* the whole screen goes dark for the limit punchline, so his face leaves before the odd expressions [Samin, 2026-12-04] */
#limScr{{position:absolute;inset:0;opacity:0;z-index:0;
  background:repeating-linear-gradient(0deg,rgba(255,255,255,.04) 0 6px,transparent 6px 12px),
    linear-gradient(180deg,#282c48 0 30%,#30365a 30% 62%,#3a4268 62% 82%,#404868 82%)}}
.track{{position:absolute;height:30px;background:#dfe6f5;border:3px solid {NAVY}}}
.fill{{position:absolute;left:0;top:0;height:100%;width:100%;transform-origin:0 50%}}
.mcard{{position:absolute;width:230px;height:255px;background:#fffaf0;border:5px solid #fffaf0;outline:4px solid {NAVY};
  box-shadow:10px 10px 0 rgba(29,43,83,.42);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;opacity:0}}
.mcard img{{width:88px;height:88px;object-fit:contain}}
.mcard .mn{{font:800 30px/1 'Hanken Grotesk';color:{NAVY};letter-spacing:-.02em}}
.mcard .mb{{font:800 20px/1 'JetBrains Mono';padding:6px 14px;background:{GRN};color:#fff;box-shadow:3px 3px 0 {NAVY}}}
.mcard.last .mb{{background:{OR}}}
.fslot{{position:absolute;left:26px;right:26px;height:78px;border:3px solid {NAVY};background:#fff;
  display:flex;align-items:center;justify-content:space-between;padding:0 20px;font:700 26px 'JetBrains Mono';color:{NAVY};opacity:0}}
.fslot .st{{font:800 22px 'JetBrains Mono';padding:6px 14px;color:#fff}}
.term{{position:absolute;left:28px;right:28px;font:700 28px/44px 'JetBrains Mono';color:{NAVY};white-space:pre}}
.brick{{position:absolute;height:104px;border:5px solid #404868;box-shadow:12px 12px 0 rgba(64,72,104,.45);
  background:linear-gradient(#a8a8b8,#a8a8b8) 0 0/100% 8px no-repeat,repeating-linear-gradient(0deg,transparent 0 46px,#404868 46px 50px),
    repeating-linear-gradient(90deg,#808088 0 88px,#404868 88px 94px);text-shadow:4px 4px 0 #404868;
  display:flex;align-items:center;justify-content:center;font:800 38px 'JetBrains Mono';color:#fff;letter-spacing:.08em}}
.slash{{position:absolute;left:18px;top:174px;width:255px;height:9px;background:{RED};transform-origin:0 50%;opacity:0}}
.meme{{position:absolute;border:6px solid #fffaf0;outline:4px solid {NAVY};box-shadow:14px 14px 0 rgba(29,43,83,.48);background:#000;overflow:hidden;opacity:0;z-index:25}}
.cap{{z-index:60 !important}}
.ring{{position:absolute;border:10px solid {OR};opacity:0;pointer-events:none;z-index:30}}
"""


def zone(k, inner, cls="zone"):
    x, y = Z[k]
    # Offset by +200x, +220y inside #lvl since #lvl starts at (-200, -220) for zero-edge-gap zoomouts
    return f'<div class="{cls}" id="z{k}" style="left:{x + 200}px;top:{y + 220}px">{inner}</div>'


def scenery():
    s = []
    # Parallax puffy outlined clouds across the tall sky (gba)
    for i, x in enumerate(range(0, WW + 1500, 440)):
        y = 180 + (i * 173) % 780
        sc = 0.9 + (i % 3) * 0.25
        cloud_svg = gba.CLOUD_SVG.replace('<svg ', '<svg viewBox="0 0 180 90" style="width:100%;height:100%" ')
        s.append(f'<div class="cloudp" data-depth="0.25" style="left:{x + 200}px;top:{y + 220}px;width:{180 * sc:.0f}px;height:{90 * sc:.0f}px;z-index:0">{cloud_svg}</div>')
    # Trees and houses along the back, flowers on the grass lip, tall-grass ground (gba)
    s.append(gba.backdrop(WW, FLF, dx=200, dy=220))
    s.append(f'<div style="{gba.ground_css(FLF + 220, 720, WW + 400)}"></div>')
    return "".join(s)


# ── HUD OVERLAYS FOR THE 3 SHORT FULL-SCREEN FACE MOMENTS (with vignette + crisp overlays!) ──
HUD = f"""
 <div id="pbox">{''.join(f'<div class="hd" style="{h}"></div>' for h in ('left:-20px;top:-20px', f'left:{(BOX[2] - BOX[0]) // 2 - 22}px;top:-20px', 'right:-20px;top:-20px', 'left:-20px;top:300px', 'right:-20px;top:300px'))}</div>
 <div class="face-overlay" id="foHook"></div>
 <!-- HOOK HUD (0.00 - 2.93s): stays up across his box (0-1.26) and the world alone (1.26-2.93) -->
 <div id="hookHud" style="position:absolute;inset:0;z-index:21">
  <div class="ctr" style="top:185px"><div class="cloudbox" style="font-size:84px;line-height:1;padding:22px 44px 10px">run Claude Code <span style="color:{OR}">free</span></div></div>
  <div class="cd" id="fcard1" style="left:58px;top:470px;width:390px;height:310px;opacity:0">
   <div class="lbl" style="left:22px;top:18px;font-size:21px">CLAUDE CODE BILL</div>
   <img src="assets/img/logos/claude-code.png" style="position:absolute;left:22px;top:60px;width:58px;height:58px;object-fit:contain">
   <div style="position:absolute;left:94px;top:64px;font:800 32px/1.05 'Hanken Grotesk';color:{NAVY}">Paid Plan</div>
   <div style="position:absolute;left:22px;top:148px;font:800 54px/1 'JetBrains Mono';color:{SOFT}">$200/mo</div>
   <div class="slash" id="sl1"></div>
   <div class="chip" id="free0" style="left:22px;top:222px;background:{OR};color:#fff;font-size:34px;padding:8px 20px;opacity:0">FREE · $0</div>
  </div>
 </div>

 <!-- FACE BEAT #2 (21.60 - 24.78s): Limit Silence! Dark moody vignette + 429 bar + Windows XP Error meme -->
 <div class="face-overlay" id="foLimit">
  <div class="ctr" style="top:185px"><div class="cloudbox" style="font-size:82px;line-height:1;padding:18px 40px 8px">hit your <span style="color:{OR}">Claude limit?</span></div></div>
  <div class="cd" id="lim4" style="left:60px;top:400px;width:960px;height:185px">
   <div class="lbl" style="left:24px;top:16px;color:{NAVY};font-size:22px">CLAUDE SESSION QUOTA</div>
   <div class="track" style="left:24px;top:58px;width:900px"><div class="fill" id="qbar" style="background:{RED}"></div></div>
   <div style="position:absolute;left:24px;top:104px;font:800 46px/1 'JetBrains Mono';color:{RED}">100% USED</div>
   <div class="chip" id="r429" style="right:24px;top:100px;background:{RED};color:#fff;font-size:28px;padding:8px 18px;opacity:0">429 · LIMIT HIT</div>
  </div>
  <div class="meme" id="mm4" style="left:200px;top:640px;width:680px;height:382px">{frames("mm4f", "m4_", 23, "assets/img/memes/xp_error")}</div>
 </div>

 <!-- THE CTA, one per export [Samin, Dec 4, 2026]: the Instagram export shows only the comment card ("Comment WORD for the
      guide."), the YouTube export only the follow card ("Follow for more AI tools like this.": his handle and a FOLLOW button
      pixel Samin presses; no link). Both live here; the JS shows the one for VARIANT. Set CTA_WORD, HANDLE and CTA (the
      export's CTA time, pinned to "@comment" or "@follow for") in the JS. -->
 <div class="face-overlay" id="foCta">
  <div class="ctr" style="top:200px"><div class="cloudbox" id="cta7" style="font-size:104px;line-height:1;padding:24px 48px 10px;opacity:0">comment <span style="color:{OR}">{CTA_WORD}</span></div></div>
  <div class="ctr" style="top:372px"><div class="chip" id="ctaSub" style="position:relative;background:{GRN};color:#fff;font-size:28px;padding:8px 22px;opacity:0">FOR THE FREE GUIDE</div></div>
  <div class="cd" id="ctaCard" style="left:60px;top:520px;width:960px;height:250px;opacity:0">
   <div class="lbl" style="left:28px;top:24px">COMMENT THE WORD</div>
   <div style="position:absolute;left:28px;top:74px;font:800 64px/1.1 'JetBrains Mono';color:{NAVY}">{CTA_WORD}<span id="ctaCur" style="color:{OR}">_</span></div>
   <div class="chip" style="left:28px;top:168px;background:{NAVY};color:#fff;font-size:26px;padding:8px 18px">→ GUIDE IN YOUR DMS</div>
  </div>
  <div class="ctr" style="top:200px"><div class="cloudbox" id="ctaB" style="font-size:100px;line-height:1;padding:24px 48px 10px;opacity:0">follow <span style="color:{OR}">for more</span></div></div>
  <div class="ctr" style="top:372px"><div class="chip" id="ctaSubB" style="position:relative;background:{NAVY};color:#fff;font-size:28px;padding:8px 22px;opacity:0">AI TOOLS LIKE THIS</div></div>
  <div class="cd" id="ctaCardB" style="left:60px;top:500px;width:960px;height:290px;opacity:0">
   <div style="position:absolute;left:30px;top:34px;width:130px;height:130px;background:#f8c090;border:5px solid #404868;border-radius:50%;font:400 84px/130px 'Jersey 15';text-align:center;color:#404868">S</div>
   <div style="position:absolute;left:186px;top:44px;font:800 44px/1.1 'JetBrains Mono';color:{NAVY}">{HANDLE}</div>
   <div style="position:absolute;left:186px;top:104px;font:700 26px/1.2 'JetBrains Mono';color:{SOFT}">AI tools, agents and builds</div>
   <div id="fbtn" style="position:absolute;left:186px;top:168px;font:400 64px/1 'Jersey 15';color:#fff;background:{OR};border:6px solid #404868;padding:16px 40px 8px;box-shadow:8px 8px 0 #404868">FOLLOW</div>
   <div id="fbtn2" style="position:absolute;left:186px;top:168px;font:400 64px/1 'Jersey 15';color:#fff;background:{GRN};border:6px solid #404868;padding:16px 40px 8px;box-shadow:8px 8px 0 #404868;opacity:0">FOLLOWING ✓</div>
  </div>
 </div>
"""

# ── Z1 FULL-SCREEN (2.93 - 8.94s): GitHub lever reveal · 7 BILLION ground-pound · Anime Wow meme ──
Z1 = f"""
 <h1>open source on <span>GitHub</span></h1>
 <div class="cd" id="gh1" style="left:60px;top:350px;width:960px;height:640px;z-index:4;opacity:0">
  <div class="lbl" style="left:28px;top:24px;color:{OR}">OPEN SOURCE · GITHUB · 58.8K ★</div>
  <img src="img/github-top.jpg" style="position:absolute;left:24px;top:72px;width:900px;height:184px;object-fit:contain;background:#fff;border:4px solid {NAVY}">
  <img src="img/free-tier.png" style="position:absolute;left:24px;top:276px;width:900px;height:330px;object-fit:cover;border:4px solid {NAVY}">
 </div>
 <div class="pix" id="lvr1a" style="left:470px;top:{FLF - 96}px;width:96px;height:96px;z-index:4">{blk(LEVER_UP)}</div>
 <div class="pix" id="lvr1b" style="left:470px;top:{FLF - 96}px;width:96px;height:96px;z-index:4;opacity:0">{blk(LEVER_DN)}</div>
 <div class="ctr" style="top:460px;z-index:10"><div class="cloudbox" id="b7" style="font-size:280px;line-height:.9;padding:34px 64px 12px;opacity:0"><span id="b7n">0</span><span style="color:{OR}">B+</span></div></div>
 <div class="ctr" style="top:810px;z-index:10"><div class="chip" id="b7t" style="position:relative;background:{OR};color:#fff;font:400 84px/1 'Jersey 15';padding:14px 44px 8px;letter-spacing:.06em;opacity:0">FREE AI TOKENS / MONTH</div></div>
 <div class="meme" id="mm1" style="left:210px;top:520px;width:660px;height:495px">{frames("mm1f", "m1_", 22, "img/memes/anime_wow")}</div>
 {''.join(f'<div class="pix" id="s1_{i}" style="left:0;top:0;width:64px;height:64px;z-index:12;opacity:0">{blk(STAR)}</div>' for i in range(6))}
"""

# ── Z2 FULL-SCREEN (8.94 - 15.80s): Free LLM API -> Connects Claude Code to 600+ Models -> Mind Blown ──
Z2 = f"""
 <div class="ctr" style="top:210px;z-index:6"><div class="cloudbox" id="fapi" style="font-size:146px;line-height:1;padding:28px 54px 12px;opacity:0">Free <span style="color:{OR}">LLM</span> API</div></div>
 <div class="ctr" style="top:418px;z-index:6"><div class="chip" id="fsub" style="position:relative;background:{NAVY};color:#fff;font-size:32px;padding:10px 26px;opacity:0">OPEN SOURCE · 58.8K STARS · FREE</div></div>
 <div class="cd" id="c2l" style="left:52px;top:520px;width:336px;height:240px;z-index:4;opacity:0">
  <img src="img/logos/claude-code.png" style="position:absolute;left:24px;top:28px;width:68px;height:68px;object-fit:contain">
  <div style="position:absolute;left:106px;top:34px;font:800 34px/1.05 'Hanken Grotesk';color:{NAVY}">Claude<br>Code</div>
  <div class="chip" style="left:24px;top:146px;background:{NAVY};color:#fff;font-size:22px;padding:6px 14px">YOUR TERMINAL</div>
 </div>
 <svg style="position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:5;overflow:visible">
  <path id="w2" d="M 388 640 L 474 640" fill="none" stroke="{OR}" stroke-width="12" stroke-dasharray="140" stroke-dashoffset="140"/>
 </svg>
 <div class="cd" id="c2r" style="left:474px;top:520px;width:554px;height:470px;z-index:4;opacity:0">
  <div class="lbl" style="left:20px;top:18px;color:{GRN};font-size:22px">✓ CONNECTED · 1 ENDPOINT</div>
  <img src="img/models.png" style="position:absolute;left:16px;top:58px;width:510px;height:386px;object-fit:cover;object-position:top center;border:3px solid {NAVY}">
 </div>
 <div class="chip" id="m600" style="left:52px;top:804px;width:392px;text-align:center;background:{OR};color:#fff;font:400 62px/1 'Jersey 15';padding:16px 16px 10px;opacity:0;z-index:7">600+ FREE MODELS</div>
 <div class="meme" id="mm2" style="left:190px;top:560px;width:700px;height:525px">{frames("mm2f", "m2_", 23, "img/memes/mind_blown")}</div>
 {''.join(f'<div class="pix" id="s2_{i}" style="left:0;top:0;width:56px;height:56px;z-index:9;opacity:0">{blk(STAR)}</div>' for i in range(5))}
"""

# ── Z3 FULL-SCREEN (15.80 - 21.60s): 8-Model Grid BIG in full portrait + DJ Khaled chroma-keyed ──
mcards_html = []
for idx, (name, logo, badge, _t) in enumerate(MODELS):
    col, row = idx % 4, idx // 4
    mx = 42 + col * 252
    my = 410 + row * 310
    extra_cls = " last" if idx == 7 else ""
    mcards_html.append(
        f'<div class="mcard{extra_cls}" id="mc{idx}" style="left:{mx}px;top:{my}px">'
        f'<img src="img/logos/{logo}"><div class="mn">{name}</div><div class="mb">{badge}</div></div>'
    )

Z3 = f"""
 <h1>600+ models <span>one setup</span></h1>
 {''.join(mcards_html)}
 <div class="meme" id="mm3" style="left:430px;top:850px;width:560px;height:394px">{frames("mm3f", "m3_", 15, "img/memes/dj_khaled")}</div>
 {''.join(f'<div class="pix" id="s3_{i}" style="left:0;top:0;width:56px;height:56px;z-index:9;opacity:0">{blk(SPARK)}</div>' for i in range(6))}
"""

# ── Z4 FULL-SCREEN (24.78 - 30.71s): Pull Auto-Switch Lever -> Live Fallback Chain + Router Flow ──
Z4 = f"""
 <h1>it <span>auto-switches</span> live.</h1>
 <div class="pix" id="lvr4a" style="left:790px;top:{FLF - 96}px;width:96px;height:96px;z-index:4">{blk(LEVER_UP)}</div>
 <div class="pix" id="lvr4b" style="left:790px;top:{FLF - 96}px;width:96px;height:96px;z-index:4;opacity:0">{blk(LEVER_DN)}</div>
 <div class="cd" id="fb4" style="left:56px;top:360px;width:968px;height:750px;z-index:5;opacity:0">
  <div class="lbl" style="left:28px;top:24px;color:{OR}">FREELLMAPI · LIVE FALLBACK CHAIN</div>
  <div class="fslot" id="fs0" style="top:76px"><span>1 · Claude / Groq</span><span class="st" style="background:{RED}">429 SKIPPED</span></div>
  <div class="fslot" id="fs1" style="top:172px;border-color:{GRN};border-width:4px"><span>2 · Qwen3 235B (Free)</span><span class="st" style="background:{GRN}">✓ 200 ACTIVE</span></div>
  <div class="fslot" id="fs2" style="top:268px"><span>3 · Gemini 2.5 · GLM-4.7</span><span class="st" style="background:{NAVY}">READY</span></div>
  <img src="img/router-flow.png" style="position:absolute;left:26px;top:372px;width:904px;height:340px;object-fit:cover;border:4px solid {NAVY}">
 </div>
 <div class="chip" id="live4" style="left:56px;top:1148px;background:{GRN};color:#fff;font-size:34px;padding:12px 28px;opacity:0;z-index:8">● SESSION KEEPS GOING</div>
"""

# ── Z5 FULL-SCREEN (30.71 - 35.71s): Spiderman Meme -> Pixel Claude carries HANDOFF.md across ──
Z5 = f"""
 <h1>auto <span>context handoff</span></h1>
 <div class="cd" id="ma5" style="left:52px;top:370px;width:300px;height:180px;z-index:4">
  <div class="lbl" style="left:22px;top:18px">MODEL A</div>
  <div style="position:absolute;left:22px;top:60px;font:800 36px 'Hanken Grotesk';color:{NAVY}">Limit Hit</div>
  <div class="chip" style="left:22px;top:114px;background:{RED};color:#fff;font-size:21px;padding:5px 14px">429 PAUSED</div>
 </div>
 <div class="cd" id="mb5" style="left:728px;top:370px;width:300px;height:180px;z-index:4">
  <div class="lbl" style="left:22px;top:18px;color:{GRN}">MODEL B</div>
  <div style="position:absolute;left:22px;top:60px;font:800 36px 'Hanken Grotesk';color:{NAVY}">Next Model</div>
  <div class="chip" id="mbst" style="left:22px;top:114px;background:{SOFT};color:#fff;font-size:21px;padding:5px 14px">WAITING</div>
 </div>
 <svg style="position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:5;overflow:visible">
  <path id="w5" d="M 352 460 L 728 460" fill="none" stroke="{OR}" stroke-width="12" stroke-dasharray="400" stroke-dashoffset="400"/>
 </svg>
 <div class="meme" id="mm5" style="left:240px;top:610px;width:600px;height:382px"><img src="img/memes/spiderman_pointing.png" style="width:100%;height:100%;object-fit:cover"></div>
 <div class="cd" id="note5" style="left:70px;top:620px;width:940px;height:340px;z-index:4;opacity:0">
  <div class="lbl" style="left:28px;top:24px;color:{OR}">SESSION NOTE · AUTO-GENERATED</div>
  <div class="term" id="t5a" style="top:84px"></div>
  <div class="term" id="t5b" style="top:154px;color:{GRN}"></div>
  <div class="term" id="t5c" style="top:224px;color:{OR}"></div>
 </div>
 <div id="book5" class="pix" style="left:0;top:0;width:128px;height:90px;z-index:35;opacity:0">{blk(BOOK)}</div>
"""

# ── Z6 FULL-SCREEN (35.71 - 39.22s): SMASH THE HARD CEILING -> Golden Sunbeams + BIG Claude! ──
Z6 = f"""
 <div class="beams" id="beams6" style="z-index:0"></div>
 <div class="brick" id="brkL" style="left:50px;top:620px;width:490px;z-index:5">HARD&nbsp;</div>
 <div class="brick" id="brkR" style="left:540px;top:620px;width:490px;z-index:5">&nbsp;CEILING</div>
 <div class="cd" id="ses6" style="left:70px;top:820px;width:620px;height:250px;z-index:4">
  <div class="lbl" style="left:28px;top:24px">CLAUDE CODE · FREELLMAPI</div>
  <div style="position:absolute;left:28px;top:76px;font:800 54px/1.08 'Hanken Grotesk';color:{NAVY}">Keep building.<br><span style="color:{OR}">No hard ceiling.</span></div>
 </div>
 <div class="ctr" style="top:280px;z-index:8"><div class="cloudbox" id="noc6" style="font-size:146px;line-height:1;padding:30px 56px 12px;opacity:0">no <span style="color:{OR}">hard ceiling</span></div></div>
 {''.join(f'<div class="pix" id="s6_{i}" style="left:0;top:0;width:68px;height:68px;z-index:9;opacity:0">{blk(STAR)}</div>' for i in range(6))}
"""

# ── Z7 FULL-SCREEN (39.22 - 41.35s): The Full Setup is Free + Free Real Estate meme! ──
Z7 = f"""
 <h1>the full <span>setup</span></h1>
 <div class="cd" id="dm7" style="left:60px;top:350px;width:960px;height:260px;z-index:4;opacity:0">
  <div class="lbl" style="left:28px;top:24px">IN YOUR DMS</div>
  <div style="position:absolute;left:28px;top:74px;font:800 44px/1.1 'JetBrains Mono';color:{NAVY}">FreeLLMAPI + Claude Code</div>
  <div class="chip" id="free7" style="left:28px;top:164px;background:{GRN};color:#fff;font-size:32px;padding:10px 24px;opacity:0">100% FREE · OPEN SOURCE</div>
 </div>
 <div class="meme" id="mm7" style="left:190px;top:680px;width:700px;height:406px">{frames("mm7f", "m7_", 25, "img/memes/free_real_estate")}</div>
"""

SCENES = f"""
<div class="scn" id="lvl">
 <div class="mood slate" id="mSlate" data-depth="0" data-fixy="1" style="opacity:0;width:1600px;height:2500px"></div>
 <div class="mood bp" id="mBp" data-depth="0" data-fixy="1" style="opacity:0;width:1600px;height:2500px"></div>
 <div class="mood gold" id="mGold" data-depth="0" data-fixy="1" style="opacity:0;width:1600px;height:2500px"></div>
 {scenery()}
 {zone(1, Z1)}{zone(2, Z2)}{zone(3, Z3)}{zone(4, Z4)}{zone(5, Z5)}{zone(6, Z6)}{zone(7, Z7)}
</div>
"""

JS = """const T = __T__;
const ZX = {1:0, 2:1300, 3:2600, 4:3900, 5:5200, 6:6500, 7:7800};
const FLF = 1480;
const wx = (z, x) => ZX[z] + x;
const txt = (id, s) => { document.getElementById(id).textContent = s; };
scene(0, '#lvl');
tl.set('#qbar', {scaleX:0.15}, 0);
tl.set('#sl1', {scaleX:0, rotation:-8}, 0);
tl.set('#gh1', {y:260}, 0);
tl.set('#z1 h1', {opacity:0}, 0); tl.set('#z1 h1', {opacity:1}, 2.931);   // the hook's own title owns the top until 2.93

// Dynamic camera focus helper: smoothly centers world point (cx, cy) at scale s (min scale >= 1.0)!
function camF(t, cx, cy, s, d, ease) {
  cam(t, cx - 540 / s, cy - 960 / s, s, d, ease);
}

// The world is always on screen. While he is shown, his box sits bottom right over it (finish.mjs draws him in it),
// with an optional overlay of scene graphics; modeWorld takes the box and the overlays away.
const SHOWN = __SHOWN__;
const EDGE = __EDGE__, PERCH_L = __PL__, PERCH_R = __PR__;
function modeBox(t, overlaySel) {
  tl.set('.top', {height:1920}, t);
  tl.set('#lvl', {opacity:1}, t);
  tl.set(['#g', '#gsh'], {opacity:1}, t);
  tl.set('.face-overlay', {opacity:0}, t);
  if (overlaySel) tl.set(overlaySel, {opacity:1}, t);
  tl.set('#pbox', {opacity:1}, t);   // a hard cut: finish.mjs draws him in at the same frame
}
function modeWorld(t) {
  tl.set('.top', {height:1920}, t);
  tl.set('#lvl', {opacity:1}, t);
  tl.set(['#g', '#gsh'], {opacity:1}, t);
  tl.set(['.face-overlay', '#pbox'], {opacity:0}, t);
}
tl.set('#pbox', {opacity:0}, 0);

// Captions: between the scene and his box while he is shown, on the grass otherwise
const KEY_RE = /\\b(FREE|BILLION|600|LIMIT|SWITCH|NOTE|CEILING|OVERFLOW)\\b/;
function capPosY(t) {
  if (SHOWN.some(([a, b]) => t >= a - 0.02 && t < b - 0.02)) return __CAPY__;
  return 1675;
}
D.CAPS.forEach((c, i) => {
  const el = document.getElementById('c' + i);
  const y = capPosY(c.t0);
  tl.set('#c' + i, {xPercent:-50, yPercent:-50, x:0, y:y - 998}, c.t0);
  if (KEY_RE.test(c.txt)) {
    if (el) el.classList.add('keycap');
    tl.fromTo('#c' + i, {scale:1.18}, {scale:1, duration:0.1, ease:S(3), immediateRender:false}, c.t0);
  }
});

function pop(sel, t, s) { tl.fromTo(sel, {opacity:0, scale:s || 1.35}, {opacity:1, scale:1, duration:0.12, ease:S(3)}, t); }
function playMeme(boxId, prefix, n, t0, dur, rot) {
  tl.fromTo(boxId, {opacity:0, scale:0.72, rotation:rot * 2}, {opacity:1, scale:1, rotation:rot, duration:0.1, ease:S(3)}, t0);
  if (n > 1) {
    for (let i = 0; i < n; i++) {
      const ft = t0 + (i / 15);
      if (ft >= t0 + dur) break;
      if (i > 0) tl.set('#' + prefix + (i - 1), {display:'none'}, ft);
      tl.set('#' + prefix + i, {display:'block'}, ft);
    }
  }
  tl.to(boxId, {opacity:0, scale:0.85, duration:0.08, ease:S(2)}, t0 + dur);
}
function burstAt(ids, t, x, y, spread) {
  ids.forEach((id, i) => {
    const a = i / ids.length * 6.283 + 0.35, r = spread || 180;
    tl.set(id, {x:x, y:y, opacity:1, scale:0.6}, t);
    tl.to(id, {x:x + Math.cos(a) * r, y:y + Math.sin(a) * r * 0.7 - 44, scale:1, duration:0.24, ease:S(4)}, t);
    tl.to(id, {opacity:0, duration:0.08, ease:S(2)}, t + 0.34);
  });
}

// ═══ BEAT 1: HOOK (0.00 - 2.93s): the world from frame 0, him in his box until "basically" ═══
modeBox(0, '#foHook');
// Claude stands on the left of his box's top edge (the camera holds still while the box is up, so world = screen)
ground(0, EDGE);
tl.set('#g', {x:PERCH_L, y:EDGE}, 0);
pose(0, 'idle');
camF(0, 540, 960, 1.0, 0);
// BASS DROP on "Claude Code" (0.64s): the bill card slams in, Claude jumps on the box edge
shake(0.64, 7, 3);
tl.fromTo('#fcard1', {opacity:0, x:-40}, {opacity:1, x:0, duration:0.14, ease:S(3)}, 0.64);
hop(0.66, PERCH_L, EDGE, EDGE - 130); pose(0.9, 'pointup');
// "basically" (1.26s) -> his box drops away (the takes after it pull faces); Claude drops to the grass and walks
// under the bill card as it slides to centre stage big.
modeWorld(1.26);
ground(1.26, FLF); tl.to('#g', {y:FLF, duration:0.12, ease:S(4)}, 1.26);
pose(1.26, 'jump'); pose(1.38, 'run'); moveX(1.38, 0.24, 330, 5); pose(1.62, 'lookur');
camF(1.26, 540, 980, 1.06, 0);
camF(1.28, 540, 940, 1.12, 1.62, 'none');
tl.to('#fcard1', {x:287, y:135, scale:1.75, duration:0.16, ease:S(4)}, 1.26);
// "free." (2.14s) -> red slash + FREE $0 stamp + Claude hops for joy!
tl.to('#sl1', {opacity:1, scaleX:1, duration:0.12, ease:S(3)}, 2.08);
pop('#free0', 2.14, 1.5);
hop(2.10, 330, FLF, FLF - 150);
pose(2.36, 'up');
tl.set('#hookHud', {opacity:0}, 2.931);

// ═══ BEAT 2: FULL-SCREEN PIXEL WORLD Z1 (2.93 - 8.94s) — GitHub Lever + 7B+ Pound + Anime Wow ═══
modeWorld(2.931);
ground(2.931, FLF);
tl.set('#g', {x:330, y:FLF}, 2.931);
camF(2.931, 540, 960, 1.0, 0);
// Claude sprints right -> camera zooms in smoothly onto lever pull!
pose(2.931, 'run'); moveX(2.931, 0.65, 390, 10);
camF(3.0, 520, 1120, 1.15, 0.55, 'power2.out');
pose(3.58, 'strain');
tl.set('#lvr1a', {opacity:0}, 3.66); tl.set('#lvr1b', {opacity:1}, 3.66);
tl.to('#gh1', {opacity:1, y:0, duration:0.26, ease:S(6)}, 3.66);
// Pull out wide so the full GitHub + 10.1B proof card reads crisply, then gently push in
camF(3.72, 540, 960, 1.0, 0.35, 'power2.out');
camF(4.10, 540, 880, 1.06, 1.35, 'none');
pose(3.95, 'pointup');
// "7 billion" (5.74s) -> crouch, super-hop, ground-pound + PUNCH ZOOM IN!
walk(4.8, 5.35); moveX(4.8, 0.55, 440, 8);
pose(5.45, 'crouch');
pose(5.56, 'jump'); tl.to('#g', {y:FLF - 250, duration:0.09, ease:S(3)}, 5.56);
tl.to('#g', {y:FLF, duration:0.09, ease:S(3)}, 5.65);
pose(5.74, 'crouch'); land(5.74); shake(5.74, 8, 4); puffs(5.74, [[350,FLF - 25],[590,FLF - 25]]);
camF(5.74, 540, 920, 1.14, 0.14, 'power3.out');
camF(6.05, 540, 960, 1.0, 0.45, 'power2.out');
tl.to('#gh1', {opacity:0.2, duration:0.08}, 5.74);
pop('#b7', 5.74, 1.5);
const c7 = {v:0};
tl.fromTo(c7, {v:0}, {v:7, duration:0.42, ease:'none', onUpdate:() => txt('b7n', Math.round(c7.v))}, 5.74);
burstAt(['#s1_0','#s1_1','#s1_2','#s1_3','#s1_4','#s1_5'], 6.18, 540, 620, 240);
pose(6.18, 'up');
pop('#b7t', 6.76, 1.3);
// Anime Wow meme (7.48s - 8.85s) + dynamic push-in zoom!
tl.to(['#b7', '#b7t'], {opacity:0, duration:0.08}, 7.44);
playMeme('#mm1', 'm1_', 22, 7.48, 1.36, -2.5);
camF(7.48, 540, 940, 1.10, 1.30, 'power1.out');
pose(7.48, 'wide');

// ═══ BEAT 3: FULL-SCREEN PIXEL WORLD Z2 (8.94 - 15.80s) — Free LLM API -> Connects 600+ Models -> Mind Blown ═══
pose(8.942, 'dash'); tl.to('#g', {x:wx(2, 180), duration:0.28, ease:S(6)}, 8.942);
camF(8.942, wx(2, 540), 960, 1.0, 0.28, 'power3.inOut');
ghosts(8.96, [[650,FLF],[860,FLF],[1080,FLF],[1260,FLF]], 0.25);
speed(8.96, [1200, 1270, 1340, 1410], 500, 1450);
// he skids into the box's left edge and hops up onto it
pose(9.24, 'skid'); puffs(9.24, [[wx(2,160),FLF - 25],[wx(2,280),FLF - 25]]);
ground(9.30, EDGE); hop(9.30, wx(2, PERCH_L), EDGE, EDGE - 120);
pose(9.54, 'up');
pop('#fapi', 9.54, 0.72);
tl.fromTo('#fsub', {opacity:0, y:16}, {opacity:1, y:0, duration:0.12, ease:S(3)}, 10.10);
// box gone (10.40): he hops down to the grass, the camera starts its push
ground(10.40, FLF); hop(10.40, wx(2, 240), FLF, EDGE - 90);
camF(10.40, wx(2, 540), 920, 1.08, 1.2, 'power1.out');
// "connects Claude Code" (11.64s) -> pull out wide + animate orange connection wire to real models.png!
camF(11.64, wx(2, 540), 960, 1.0, 0.24, 'power2.out');
tl.fromTo('#c2l', {opacity:0, x:-28}, {opacity:1, x:0, duration:0.14, ease:S(3)}, 11.64);
pose(11.64, 'point');
tl.to('#w2', {strokeDashoffset:0, duration:0.24, ease:S(5)}, 12.10);
tl.fromTo('#c2r', {opacity:0, y:28}, {opacity:1, y:0, duration:0.18, ease:S(4)}, 12.42);
// "600 free AI models" (13.04s) -> hop + punch zoom in + star burst!
hop(12.90, wx(2, 280), FLF, FLF - 160);
pop('#m600', 13.04, 1.45);
camF(13.04, wx(2, 540), 900, 1.08, 0.20, 'power2.out');
burstAt(['#s2_0','#s2_1','#s2_2','#s2_3','#s2_4'], 13.08, 250, 860, 180);
pose(13.16, 'up');
// Mind Blown meme (14.10s - 15.65s) + dynamic zoom-in!
tl.to(['#c2l', '#c2r', '#m600'], {opacity:0.2, duration:0.08}, 14.08);
playMeme('#mm2', 'm2_', 23, 14.10, 1.55, 2.5);
camF(14.10, wx(2, 540), 890, 1.14, 1.50, 'power1.out');
pose(14.15, 'wide');
hop(14.40, wx(2, 435), FLF, FLF - 140);
pose(14.70, 'wide');

// ═══ BEAT 4: FULL-SCREEN PIXEL WORLD Z3 (15.80 - 21.60s) — 8-Model Grid + DJ Khaled ═══
pose(15.80, 'dash'); tl.to('#g', {x:wx(3, 80), duration:0.24, ease:S(5)}, 15.80);
camF(15.80, wx(3, 540), 960, 1.0, 0.24, 'power3.inOut');
mood(15.80, '#mBp', 1, 0.16);
pose(16.04, 'skid');
const mt = [15.940, 16.740, 17.580, 18.618, 19.223, 19.560, 20.180, 20.640];
const gx3 = [110, 360, 610, 840, 130, 380, 620, 840];
mt.forEach((t, i) => {
  tl.fromTo('#mc' + i, {opacity:0, scale:0.68, y:24}, {opacity:1, scale:1, y:0, duration:0.12, ease:S(3)}, t);
  if (i > 0) {
    pose(t - 0.12, 'run');
    tl.to('#g', {x:wx(3, gx3[i]), duration:0.16, ease:S(4)}, t - 0.12);
  }
  pose(t + 0.04, i === 7 ? 'up' : 'pointup');
});
// Gentle centered dynamic push-in & pull-out so all 4 columns stay cleanly framed!
camF(16.0, wx(3, 540), 920, 1.06, 2.5, 'none');
camF(18.6, wx(3, 540), 960, 1.01, 1.8, 'power1.inOut');
burstAt(['#s3_0','#s3_1','#s3_2','#s3_3','#s3_4','#s3_5'], 20.68, 860, 920, 180);
playMeme('#mm3', 'm3_', 15, 20.60, 0.96, -2.5);
camF(20.60, wx(3, 540), 980, 1.07, 0.90, 'power2.out');

// ═══ BEAT 6: FULL-SCREEN FACE + DARK VIGNETTE — LIMIT SILENCE! (21.60 - 24.78s) ═══
// The limit beat: the world goes grey at the start of zone 4, Claude droops, the quota bar fills, him in his box.
modeBox(21.597, '#foLimit');
mood(21.597, '#mBp', 0, 0);
mood(21.597, '#mSlate', 1, 0);
tl.set('#z4 h1', {opacity:0}, 21.597); tl.set('#z4 h1', {opacity:1}, 24.788);
// Claude sits slumped on the left of the box's top edge; on the 429 he is flattened onto it
ground(21.597, EDGE);
tl.set('#g', {x:wx(4, PERCH_L), y:EDGE}, 21.597);
pose(21.597, 'sit');
camF(21.597, wx(4, 540), 960, 1.0, 0);
tl.to('#qbar', {scaleX:1, duration:0.35, ease:S(7)}, 22.10);
pop('#r429', 22.34, 1.5);
shake(22.34, 7, 4);
pose(22.34, 'flat'); pose(22.9, 'sit');
// "just being done" (23.40s): his box drops away before the raised-brow takes; Claude falls to the grass
tl.set('#pbox', {opacity:0}, 23.40);
ground(23.40, FLF); pose(23.40, 'jump'); tl.to('#g', {y:FLF, duration:0.12, ease:S(4)}, 23.40); pose(23.52, 'lookdn');
playMeme('#mm4', 'm4_', 23, 23.25, 1.48, -1.5);
tl.to('#mm4', {scale:1.18, y:90, duration:0.25, ease:S(4)}, 23.40);

// ═══ BEAT 7: FULL-SCREEN PIXEL WORLD Z4 (24.78 - 30.71s) — Auto-Switch Lever + Live Fallback ═══
modeWorld(24.788);
ground(24.788, FLF);
tl.set('#g', {x:wx(4, 120), y:FLF}, 24.788);
camF(24.788, wx(4, 540), 980, 1.0, 0);
mood(24.788, '#mSlate', 1, 0);
// Sprint right to the auto-switch lever + dynamic zoom-in onto Claude pulling it!
pose(24.86, 'run'); moveX(24.86, 1.1, wx(4, 720), 14);
camF(25.20, wx(4, 700), 1260, 1.24, 1.30, 'power2.out');
pose(26.15, 'crouch');
// PULL LEVER AT 26.70s — slate lifts, music slams back in, pull back wide to reveal Live Fallback!
pose(26.70, 'strain');
tl.set('#lvr4a', {opacity:0}, 26.70); tl.set('#lvr4b', {opacity:1}, 26.70);
mood(26.70, '#mSlate', 0, 0.14);
camF(26.74, wx(4, 540), 960, 1.0, 0.34, 'power3.out');
tl.fromTo('#fb4', {opacity:0, y:32}, {opacity:1, y:0, duration:0.16, ease:S(4)}, 26.74);
tl.fromTo('#fs0', {opacity:0, x:-22}, {opacity:1, x:0, duration:0.12, ease:S(3)}, 26.90);
pose(27.20, 'pointl');
// "next best option" (28.20s) -> punch zoom in gently as ✓ 200 ACTIVE hits
tl.fromTo('#fs1', {opacity:0, scale:1.1}, {opacity:1, scale:1, duration:0.14, ease:S(3)}, 28.20);
camF(28.20, wx(4, 540), 900, 1.08, 1.80, 'power1.out');
pose(28.20, 'up');
tl.fromTo('#fs2', {opacity:0, x:-22}, {opacity:1, x:0, duration:0.12, ease:S(3)}, 28.85);
// "keep the session going" (29.34s)
pop('#live4', 29.34, 1.3);
hop(29.34, wx(4, 730), FLF, FLF - 140);

// ═══ BEAT 8: FULL-SCREEN PIXEL WORLD Z5 (30.71 - 35.71s) — Spiderman -> Follow-Cam Notebook Carry! ═══
pose(30.712, 'dash'); tl.to('#g', {x:wx(5, 110), duration:0.24, ease:S(5)}, 30.712);
camF(30.712, wx(5, 540), 960, 1.0, 0.24, 'power3.inOut');
mood(30.712, '#mBp', 1, 0.16);
// he hops up onto the box's left edge and points up at the two models
ground(30.96, EDGE); hop(30.96, wx(5, PERCH_L), EDGE, EDGE - 120);
playMeme('#mm5', 'm5_', 1, 31.05, 0.95, 2.0);
pose(31.20, 'point');
// box gone (31.95): down to the grass; "leaves the new model a note" (31.98s) -> grabs HANDOFF.md, runs across
ground(31.95, FLF); tl.set('#g', {y:FLF}, 31.95);
pose(31.98, 'carry');
tl.set('#book5', {x:130, y:FLF - 205, opacity:1}, 31.98);
camF(31.98, wx(5, 260), 1160, 1.18, 0.16, 'power2.out');
tl.to('#g', {x:wx(5, 760), duration:0.95, ease:S(14)}, 32.10);
tl.to('#book5', {x:780, duration:0.95, ease:S(14)}, 32.10);
camF(32.10, wx(5, 760), 1160, 1.18, 0.92, 'none');
tl.to('#w5', {strokeDashoffset:0, duration:0.85, ease:S(12)}, 32.15);
// Drop note on "a note" (33.02s) -> pull out wide & slow push-in as terminal types all 3 lines!
camF(33.02, wx(5, 540), 940, 1.0, 0.28, 'power3.out');
camF(33.35, wx(5, 540), 900, 1.08, 2.25, 'none');
tl.set('#mbst', {backgroundColor:'#2d9c5a'}, 33.02);
tl.call(() => txt('mbst', '✓ ACTIVE'), [], 33.02);
tl.to('#book5', {y:590, opacity:0, duration:0.14, ease:S(3)}, 33.02);
pose(33.05, 'up');
tl.fromTo('#note5', {opacity:0, y:28}, {opacity:1, y:0, duration:0.14, ease:S(3)}, 33.02);
typeInto('t5a', T.h1, 33.10, 0.60);
typeInto('t5b', T.h2, 33.75, 0.72);
typeInto('t5c', T.h3, 34.55, 0.72);
pose(34.84, 'pointup'); blink(35.2);

// ═══ BEAT 9: FULL-SCREEN PIXEL WORLD Z6 (35.71 - 39.22s) — TIGHT CROUCH ZOOM -> VINE BOOM CEILING SMASH! ═══
pose(35.712, 'dash'); tl.to('#g', {x:wx(6, 435), duration:0.24, ease:S(5)}, 35.712);
camF(35.712, wx(6, 540), 960, 1.0, 0.24, 'power3.inOut');
mood(35.712, '#mBp', 0, 0.12);
pose(35.96, 'idle');
pose(36.80, 'lookur');
// Dramatic tight zoom-in on Claude crouching during the 0.48s pre-boom silence!!
pose(37.75, 'crouch');
camF(37.75, wx(6, 540), 1240, 1.25, 0.42, 'power2.in');
pose(38.04, 'jump');
tl.to('#g', {y:640, duration:0.24, ease:S(6)}, 38.04);
// SMASH AT 38.30s — VINE BOOM + WHIP WIDE + GOLDEN SUNBEAMS + GIANT HAPPY CLAUDE!!
pose(38.30, 'up');
camF(38.30, wx(6, 540), 960, 1.0, 0.16, 'power3.out');
camF(38.50, wx(6, 540), 940, 1.07, 0.70, 'power1.out');
shake(38.30, 10, 5);
mood(38.30, '#mGold', 1, 0.08);
tl.fromTo('#beams6', {opacity:0}, {opacity:1, duration:0.1, ease:S(2)}, 38.30);
tl.to('#brkL', {x:-420, y:-280, rotation:-28, opacity:0, duration:0.32, ease:S(6)}, 38.30);
tl.to('#brkR', {x:420, y:-280, rotation:28, opacity:0, duration:0.32, ease:S(6)}, 38.30);
pop('#noc6', 38.30, 1.45);
burstAt(['#s6_0','#s6_1','#s6_2','#s6_3','#s6_4','#s6_5'], 38.30, 540, 620, 260);
tl.set('#g', {opacity:0}, 38.42);
tl.set('#G', {opacity:1}, 38.42);
big(38.42, 'up-happy');
tl.fromTo('#G', {x:wx(6, 520), y:1720}, {x:wx(6, 520), y:FLF, duration:0.12, ease:S(3), immediateRender:false}, 38.42);
tl.to('#G', {y:1750, duration:0.08, ease:S(2)}, 39.12); bigoff(39.22);

// ═══ BEAT 10: FULL-SCREEN PIXEL WORLD Z7 (39.22 - 41.35s) — Free Setup + Free Real Estate Meme! ═══
camF(39.221, wx(7, 540), 960, 1.0, 0.22, 'power3.inOut');
mood(39.221, '#mGold', 0, 0.16);
tl.set('#g', {opacity:1, x:wx(7, 120), y:FLF}, 39.221);
pose(39.221, 'dash');
tl.to('#g', {x:wx(7, 790), duration:0.24, ease:S(5)}, 39.24);
pose(39.50, 'skid'); pose(39.65, 'up');
tl.fromTo('#dm7', {opacity:0, y:24}, {opacity:1, y:0, duration:0.14, ease:S(3)}, 39.35);
playMeme('#mm7', 'm7_', 25, 39.65, 1.65, -2.5);
pop('#free7', 40.14, 1.35);
camF(39.65, wx(7, 540), 900, 1.10, 1.65, 'power1.out');

// ═══ THE CTA, one per export [Samin, Dec 4, 2026], in his last box window, still in the last zone ═══
// Instagram (VARIANT "ig"): the comment card, CTA pinned to "@comment". YouTube ("yt"): the follow card, CTA pinned to
// "@follow for". Pin it to words.json. Claude waves then points from the box's left edge.
const CTA = 41.35;
modeBox(CTA, '#foCta');
tl.set(['#z7 h1', '#dm7', '#mm7'], {opacity:0}, CTA);
mood(CTA, '#mGold', 0, 0);
camF(CTA, wx(7, 540), 960, 1.0, 0);
tl.set('#g', {x:wx(7, PERCH_L), y:EDGE}, CTA); ground(CTA, EDGE);
pose(CTA, 'wave');
if (VARIANT === 'ig') {
  pop('#cta7', CTA + 0.09, 1.4);
  tl.fromTo('#ctaSub', {opacity:0, y:16}, {opacity:1, y:0, duration:0.14, ease:S(3)}, CTA + 0.6);
  tl.fromTo('#ctaCard', {opacity:0, y:28}, {opacity:1, y:0, duration:0.14, ease:S(3)}, CTA + 0.57);
  [0.75, 1.15].forEach((d, i) => tl.set('#ctaCur', {opacity: i % 2 ? 1 : 0}, CTA + d));
  pose(CTA + 0.55, 'idle'); pose(CTA + 0.75, 'point');
} else {
  // the follow card; pixel Samin hops up and presses FOLLOW, it flips to FOLLOWING
  pop('#ctaB', CTA + 0.06, 1.4);
  tl.fromTo('#ctaSubB', {opacity:0, y:16}, {opacity:1, y:0, duration:0.14, ease:S(3)}, CTA + 0.2);
  tl.fromTo('#ctaCardB', {opacity:0, y:28}, {opacity:1, y:0, duration:0.14, ease:S(3)}, CTA + 0.25);
  tl.to('#fbtn', {scale:0.9, duration:0.06, ease:S(2)}, CTA + 0.75);
  tl.set('#fbtn', {opacity:0}, CTA + 0.83);
  tl.fromTo('#fbtn2', {opacity:0, scale:0.9}, {opacity:1, scale:1, duration:0.1, ease:S(3)}, CTA + 0.83);
  pose(CTA + 0.3, 'point');
}

// ═══ his two short appearances mid-reel (the box only; the scene keeps playing above it) ═══
modeBox(8.942); tl.set('#pbox', {opacity:0}, 10.40);
modeBox(30.712); tl.set('#pbox', {opacity:0}, 31.95);
"""

# ── the pixel Samin, working next to Claude in every zone [Samin, 2026-12-04] ──
STAGE = gba.sam_stage(10)
CSS += gba.SAM_CSS
SAM = """
const F = FLF;
// While his box is up, pixel Samin stands (or sits, legs over the edge) on the right of its top edge, and drops to
// the grass when it goes [Samin, 2026-12-04: "the character should interact with the edges and use them"].
function sdrop(t) { spose(t, 'jump'); tl.to('#sam', {y: F, duration: 0.12, ease: 'steps(4)'}, t); spose(t + 0.12, 'idle'); }
// hook: waves from the box edge; cheers on the drop; drops off and walks over to point at the bill
sat(0, PERCH_R, EDGE, 'wave'); spose(0.3, 'idle'); spose(0.64, 'up'); spose(0.95, 'idle');
sdrop(1.26); swalk(1.38, 1.7); smove(1.38, 0.32, 600); spose(1.7, 'point'); shop(2.14, 600, F);
// zone 1: he pulls the lever with Claude, points at the proof, jumps on "7 billion"
spose(2.931, 'walk'); smove(2.931, 0.6, 180); spose(3.53, 'idle'); spose(3.66, 'up'); spose(3.95, 'point');
spose(5.45, 'idle'); shop(5.62, 180, F); spose(6.3, 'point'); spose(7.48, 'up');
// zone 2: dashes after Claude, cheers the title, types the connection, jumps on "600"
sat(8.942, wx(2, PERCH_R), EDGE, 'wave'); spose(9.25, 'idle'); spose(9.54, 'up'); spose(10.1, 'idle');
sdrop(10.40); swalk(10.52, 11.3); smove(10.52, 0.78, wx(2, 30));
spose(11.64, 'type'); spose(12.3, 'point'); shop(13.04, wx(2, 30), F); spose(14.1, 'up');
// zone 3: points at each model as it lands
spose(15.80, 'walk'); smove(15.80, 0.24, wx(3, -20)); spose(16.04, 'point'); spose(18.6, 'idle'); spose(18.7, 'point'); spose(20.6, 'up');
// limit: he shrugs on the 429 next to the drooping Claude
sat(21.597, wx(4, PERCH_R), EDGE + 30, 'sit'); spose(22.34, 'shrug'); tl.set('#sam', {y: EDGE}, 22.34);
spose(22.9, 'sit'); tl.set('#sam', {y: EDGE + 30}, 22.9); sdrop(23.40);
// zone 4: runs to the lever with Claude, cheers the switch, points at the live chain
spose(24.86, 'walk'); swalk(24.86, 25.9); smove(24.86, 1.0, wx(4, 540)); spose(26.70, 'up'); spose(27.2, 'point');
spose(28.2, 'up'); spose(28.6, 'point'); shop(29.34, wx(4, 540), F);
// zone 5: waves Model B over; walks the handoff with Claude; types the note
sat(30.712, wx(5, PERCH_R), EDGE, 'wave'); spose(31.5, 'point'); sdrop(31.95);
swalk(32.1, 33.0); smove(32.1, 0.9, wx(5, 560)); spose(33.02, 'up'); spose(33.4, 'type'); spose(34.84, 'point');
// zone 6: watches Claude crouch, cheers the smash
spose(35.712, 'walk'); smove(35.712, 0.24, wx(6, 130)); spose(35.96, 'idle'); spose(37.75, 'idle'); shop(38.30, wx(6, 130), F);
// zone 7: the setup is free; CTA: waves next to Claude, left of his box
spose(39.221, 'walk'); smove(39.221, 0.24, wx(7, 520)); spose(39.5, 'up'); spose(40.14, 'point');
sat(CTA, wx(7, PERCH_R), EDGE, 'wave'); spose(CTA + 0.55, 'idle');
if (VARIANT === 'ig') { spose(CTA + 0.6, 'type'); spose(CTA + 1.3, 'wave'); }                     // types the comment word
else { shop(CTA + 0.6, wx(7, PERCH_R), EDGE); spose(CTA + 0.85, 'point'); spose(CTA + 1.2, 'up'); }   // presses FOLLOW
"""
JS = gba.SAM_JS + f"const VARIANT = '{VARIANT}';\n" + JS + SAM
JS = JS.replace("__T__", json.dumps({"h1": L_H1, "h2": L_H2, "h3": L_H3}, ensure_ascii=False))
JS = JS.replace("__SHOWN__", json.dumps(SHOWN)).replace("__CAPY__", str(CAP_BOX_Y))
JS = JS.replace("__EDGE__", str(EDGE)).replace("__PL__", str(PERCH_L)).replace("__PR__", str(PERCH_R))

# where finish.mjs draws him: the box's inner rect (inside the 6 px border), how far his hair rises over the top line,
# and where his head sits (measured on the cut-out: head top y 330, centre x 510 in face_full.mp4)
BOXJSON = dict(shown=SHOWN, inner=[BOX[0] + 6, BOX[1] + 6, BOX[2] - 6, 1920], pop=95, scale=0.8, head=[510, 330])

if __name__ == "__main__":
    (HERE / "box.json").write_text(json.dumps(BOXJSON, indent=1))
    main(sys.modules[__name__], sys.argv[1:])
