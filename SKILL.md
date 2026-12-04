---
name: pokemon-claude-reels
description: Samin's 8-bit handheld-RPG reel style ("Pokemon Claude reels", made Dec 4, 2026 on OVERFLOW). A 35-45 s Instagram reel set in a GBA-era pixel town - light blue sky with puffy outlined clouds, round shaded trees, small tiled-roof houses, tall grass - where the pixel Claude mascot and an 8-bit Samin act the script out together across a side-scrolling level, with dialog-box titles and captions, memes, a nostalgic chiptune bed, and Samin himself only in a framed box at the bottom right with his hair over its top line (never full screen). Use when Samin says "pokemon claude reel", "pokemon style", "8-bit reel", "pixel reel", "GBA style", "like the OVERFLOW pixel one", or asks to make, edit, restyle or re-render a reel in this look.
---

# Pokemon Claude reels

Script in, reel out, in the 8-bit town look. The worked example is OVERFLOW (Dec 4, 2026):
`~/SaminOS/Projects/chase-reel-skill/overflow-sky-dynamic.mp4`, spec `examples/overflow/short.py`.

It runs on the **sky+ side-scroller engine** in Chase's claude-edit checkout
(`~/SaminOS/Projects/chase-reel-skill/from-skool/claude-edit`, `templates/ivory/build_kit/looks/sky/`, HyperFrames 0.9.13),
plus three pieces that live here:

| Here | What it does |
|---|---|
| `engine/gba.py` | The handheld finish: outlined + shaded sprites, sky, clouds, trees, houses, flowers, tall-grass ground, dialog-box titles/cards/captions, and the **8-bit Samin** sprite (`sam_stage`, `spose`/`swalk`/`smove`/`sat`/`shop`). Linked into the sky look by `install.sh`; `plus.prep` applies it to every sky+ short |
| `tools/matte.sh` | Cuts him out of every frame of the face video (Apple Vision) and prints his head position for `box.json` |
| `tools/finish_box.mjs` | After the render: draws his room into the box and his cut-out hair over the box's top line |
| `template/short.py` | The spec to copy (OVERFLOW's): 7 zones, box windows, captions, Claude + pixel Samin choreography |
| `examples/overflow/` | OVERFLOW's spec, mix script (`mix_dynamic.mjs`) and the first `finish_box.mjs` |

Run `./install.sh` once per machine, and again after pulling Chase's repo (it re-links `gba.py` and re-applies the
6-line `plus.py` hook if a pull dropped it). Chase's repo is not Samin's: never commit or push there.

## The look (locked by Samin, Dec 4)

1. **The pixel world is always on screen**, full frame, one seamless canvas. Colours come from his GBA town reference
   (`gba.C`): sky bands `#60a8e8`..`#b8d8f0`, mint/teal grass, `#385000` tree outlines, slate `#404868` outlines and text.
   Original tiles only: no game's logos, buildings, characters or names on screen.
2. **Claude and 8-bit Samin work together.** Claude (the orange mascot, outlined and shaded, glints in his eyes) causes
   each change on the key word; pixel Samin is next to him in every zone: waves, points at the proof, types, pulls the
   lever with him, cheers the big number, shrugs on the fail. Both move like sprites (stepped eases).
3. **Samin himself never goes full screen.** He appears only in a **framed box, centred, at the bottom** (`BOX = (140,
   1300, 940)`, white border + slate outline + square handles) [Samin, Dec 4: "whenever my camera does come up, it just
   shows up in the center"], his real room inside, and **the box's top line always behind his head**: his cut-out hair
   and upper forehead rise over it (`pop` 95, `scale` 0.8), like the Cloudflare MiniMax Short. Check a crop of the line
   at every window: no line may show through his hair (`finish_box.mjs` firms the hair matte and keeps the overlay on
   even pixels for that). 4-5 short windows (`SHOWN`): the first ~1.3 s of the hook, 2 short mid-reel moments, the setup
   line of the fail beat, and the CTA. The scene keeps playing above the box; the box comes and goes on hard cuts.
3b. **The characters use the box's edges** [Samin, Dec 4: "the character should interact with the edges and use them.
   Remember that"]. While the box is up, Claude stands, sits or gets flattened on the left of its top edge (`PERCH_L`,
   feet on `EDGE`) and pixel Samin stands, waves, shrugs or sits with his legs over the right of it (`PERCH_R`); they hop
   up onto it as it appears and drop to the grass when it goes. Hold the camera still (scale 1, centre y 960) while the
   box is up, so world positions line up with the box; push and pan again once it is gone. Look for more ways to use
   any frame on screen: lean on a card's side, peek over its top, sit on a title box.
4. **His face must stay normal.** Before fixing `SHOWN`, pull frames every 0.2 s of each window
   (`ffmpeg ... fps=5,tile=8x2`) and end a window before any raised brow, grimace or wide-eyed take; the scene carries on
   without him. (OVERFLOW: the hook face goes odd after 1.4 s, the limit line after 23.6 s.)
5. **Text is a handheld dialog box**: white, slate border, light blue inner border, slate text with a pale shadow; key
   words in orange. Captions in Jersey 15; while he is shown they sit between the scene and the sprites on his box (`CAP_BOX_Y` 1010),
   otherwise on the grass (y 1675).
6. **Camera always moving**: push-ins on every reveal, punch zooms on the hits, whip-pans (0.22-0.3 s) between zones,
   moods per zone (slate for the fail, blueprint grid for "how it works", gold beams on the payoff).
7. **Memes**, shown and heard, on the punchlines (OVERFLOW has 6), green-screen ones chroma-keyed onto cream.
8. **Sound**: a nostalgic chiptune bed that **plays straight through** (Samin, Dec 4: it must not cut out on the fail
   line). One half-second breath before the biggest hit is fine. Bass drop + punch on the key word at ~0.6 s,
   `lib_*` SFX from the reel engine, mix at -14 LUFS / -1.5 dBTP. A bed ripped from YouTube is copyrighted: say so when
   handing it over (Instagram may mute it); offer a royalty-free chiptune.

## Make one

All commands from the claude-edit root (`CE`). `<slug>` = the reel's name.

1. **Inputs** in `work/<slug>/`: `script.txt`, his voice (`assets/voice.m4a` + a wav), `words.json` (word timings),
   and the face video `assets/face_full.mp4` (1080x1920 30 fps): his HeyGen digital twin on Avatar 6, made the
   hyperedit way (`reel avatar`; look `441f8b537ff742a2905bce3e8bfd4b9e`, never the photo avatar). Memes, logos and
   proof screenshots in `work/<slug>/img/`.
2. `tools/matte.sh work/<slug>/assets/face_full.mp4` -> `face_full.mask.mp4` and the `head` numbers.
3. Copy `template/short.py` to `work/<slug>/v2/sky_dynamic/short.py` (the path depth matters: `REPO = HERE.parents[3]`).
   Lay out one zone per beat (`Z`, `Z1`..`Z7`), the HUD overlays for the box windows, `SHOWN`, `BOXJSON["head"]`,
   the Claude choreography in `JS` and the pixel-Samin choreography in `SAM`. Pin every time to a spoken word.
4. `python3 work/<slug>/v2/sky_dynamic/short.py stills 0.5 2.4 ...` (it also writes `box.json`), look at every still:
   nothing under the box that matters, both sprites visible, titles clear of each other, no empty box frame
   (the box is empty in stills; finish_box fills it).
5. Render: `cd work/<slug>/v2/sky_dynamic && npx --yes hyperframes@0.9.13 render -o renders/<slug>_raw.mp4` (~30-50 s).
6. `node <skill>/tools/finish_box.mjs renders/<slug>_raw.mp4 renders/<slug>_boxed.mp4 --box box.json
   --face ../../assets/face_full.mp4 --mask ../../assets/face_full.mask.mp4`
7. Mix: copy `examples/overflow/mix_dynamic.mjs` next to the work dir, set its paths, music file and `START_FROM`,
   and its `EVENTS` (SFX and meme sounds on the beats). Run it: it masters to -14 LUFS and writes the final MP4.
8. Check: a contact sheet every 2 s, a crop of the box at each window (hair over the line, face normal), loudness.
   Show the video in chat (`![](/private/tmp/claude-501/show/<slug>.mp4)`) and the sheet. Never post it.

## Known gaps

- `skies.py` (the sky recolours for trial reels) does not recolour the GBA palette yet.
- The mix script still has OVERFLOW's paths and events hard-coded; copy and edit it per reel.
- The box frame is drawn by the page and the face by ffmpeg afterwards, so nothing on the page can sit over the box
  while he is shown.
