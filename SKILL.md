---
name: pokemon-claude-reels
description: Samin's 8-bit handheld-RPG reel style ("Pokemon Claude reels", made Dec 4, 2026 on OVERFLOW). Script in, reel out - a 35-45 s Instagram reel set in a GBA-era pixel town (light blue sky, puffy outlined clouds, round shaded trees, small tiled-roof houses, tall grass) where the pixel Claude mascot and an 8-bit Samin act the script out together across a side-scrolling level and use the edges of every frame, with dialog-box titles and captions, memes, the Hoenn Pokemon theme as the bed, and Samin himself only in a centred framed box at the bottom with his hair over its top line (never full screen). Use when Samin hands over a script for one, or says "pokemon claude reel", "pokemon style", "8-bit reel", "pixel reel", "GBA style", "like the OVERFLOW pixel one", or asks to make, edit, restyle or re-render a reel in this look.
---

# Pokemon Claude reels

**Script in, reel out**, in the 8-bit town look. When Samin hands over a script, run the whole thing without asking:
it is pre-approved (his voice clone, a HeyGen render, the render and the mix). Never post or upload it.

The approved worked example is OVERFLOW (Dec 4, 2026): `<CE>/out/overflow-sky_pokemon.mp4` (also
`~/SaminOS/Projects/chase-reel-skill/overflow-sky-dynamic.mp4`), spec `examples/overflow/short.py`, sound
`examples/overflow/mix.json`. Build every new one from it.

It runs on the **sky+ side-scroller engine** in Chase's claude-edit checkout (`CE` =
`~/SaminOS/Projects/chase-reel-skill/from-skool/claude-edit`, `templates/ivory/build_kit/looks/sky/`, HyperFrames 0.9.13).
Read that folder's `LOOK.md` for the engine helpers (`cam`, `pose`, `hop`, `moveX`, `mood`, `shake`, `big`, ...).

| Here | What it does |
|---|---|
| `tools/new.mjs <slug> <script.txt>` | Inputs from a script: his voice (ElevenLabs PVC clone, best of 4 takes), word timings, his face (HeyGen Avatar 6 twin, `motion_expressiveness: less`), the cut-out, a face sheet, the template spec and mix plan. ~5-8 min |
| `tools/finish.mjs <slug>` | Cuts the take into its two exports (rule 9) with the reel engine's `tools/variants.mjs`, then for each: check, render, box, mix, deliver `<CE>/out/<slug>-ig_pokemon.mp4` (Instagram) and `<slug>-yt_pokemon.mp4` (YouTube) + copies and contact sheets in `/private/tmp/claude-501/show/`. ~3.5 min each |
| `engine/gba.py` | The handheld finish: outlined + shaded sprites, sky, clouds, trees, houses, flowers, tall grass, dialog-box text, and the **8-bit Samin** sprite (`sam_stage`; JS `spose`/`swalk`/`smove`/`sat`/`shop`; poses idle, walk, wave, point, up, jump, shrug, sit, type). Linked into the sky look by `install.sh`; `plus.prep` applies it to every sky+ short |
| `tools/matte.sh` | Cuts him out of every frame of a face video (Apple Vision) and prints his head position for `BOXJSON["head"]` |
| `tools/finish_box.mjs` | Draws his room into the box and his cut-out hair over the box's top line |
| `tools/mix.mjs` | Voice + the Hoenn bed straight through + `mix.json` events, mastered to -14 LUFS / -1.5 dBTP |
| `template/` | `short.py` (OVERFLOW's spec, the starting point) and `mix.json` |
| `assets/` | `music/hoenn-bed.mp3` (the bed; copyrighted, kept out of git, `install.sh` downloads it), `logos/` (AI brand logos) |

Run `./install.sh` once per machine, and again after pulling Chase's repo (it re-links `gba.py`, re-applies the
6-line `plus.py` hook if a pull dropped it, and fetches the bed). Chase's repo is not Samin's: never commit or push there.
Push every commit to this skill's own repo (`Samin12/pokemon-claude-reels`, private).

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
4. **His face must stay normal.** Before fixing `SHOWN`, read `face_sheet.jpg` (5 frames a second; `new.mjs` makes it)
   and end each window before any raised brow, grimace or wide-eyed take; the scene carries on without him.
   (OVERFLOW: the hook face goes odd after 1.4 s, the limit line after 23.6 s.)
5. **Text is a handheld dialog box**: white, slate border, light blue inner border, slate text with a pale shadow; key
   words in orange. Captions in Jersey 15; while he is shown they sit between the scene and the sprites on his box
   (`CAP_BOX_Y` 1010), otherwise on the grass (y 1675).
6. **Camera always moving** (outside the box windows): push-ins on every reveal, punch zooms on the hits, whip-pans
   (0.22-0.3 s) between zones, moods per zone (slate for the fail, blueprint grid for "how it works", gold beams on the
   payoff), the big Claude once on the payoff.
7. **Memes**, shown and heard, on the punchlines (OVERFLOW has 6), green-screen ones chroma-keyed onto cream.
8. **Sound**: the **Hoenn Pokemon theme** is the bed of every reel [Samin, Dec 4: "just keep the Pokemon track"], and it
   **plays straight through** (no cut on the fail line). One half-second breath before the biggest hit is fine
   (`music.cuts`). `startFrom` 2.56 lands the theme's entry on the hook's key word at ~0.64 s (move it if the key word
   moves). Bass drop + punch on that word, `lib_*` SFX from the reel engine, meme sounds at 0.16-0.20.
9. **Two exports, one CTA each, identical before the CTA** [Samin, Dec 4, 2026: "there should be two versions ... One
   version should end with comment pages for the guide, and then the second version should be YouTube version ...
   Because YouTube doesn't have any DMs per se. We need to always remember to do these double CTAs, like different CTAs
   for the same video."]: the **Instagram** export ends on `Comment WORD for the guide.` (his last box window: the
   "comment WORD" dialog box, then the card typing WORD); the **YouTube** export ends on a follow-for-more line, e.g.
   `Follow for more AI tools like this.` (the "follow for more" box and a profile card with his handle and a FOLLOW
   button; pixel Samin hops up and presses it, it flips to FOLLOWING; no link). Never both cards in one export. How:
   `new.mjs` voices the take once with both lines at the end (the reel engine's `tools/ctas.mjs`), the spec reads its
   export from the slug (`VARIANT`), and `finish.mjs` cuts `<slug>-ig` and `<slug>-yt` from the take with the engine's
   `tools/variants.mjs` (voice, face, mask and words, cut in the silences next to the dropped line) and renders each.
   The old "Or copy the link and give this to your agent. Get the guide." is retired. The hyperedit reels do the same.
10. **Never hedge** [Samin, Dec 4, 2026: "dony say its early cut that part out"]: no "it's early", no "you set it up by
   hand", no "I haven't tried it yet" (or tested, or used). Stay accurate by leaving those claims out.
11. **"Both styles"** means a Pokemon Claude version plus a hyperedit version (the hyperedit-reels skill) of the same
   script [Samin, Dec 4, 2026].
12. **No meme ever covers the proof** [Samin, Dec 4, 2026, on the Agent Pages reel]: put the meme beside or under the
   screenshots, or hide the proof while the meme plays.

## Make one (script in, reel out)

1. `node tools/new.mjs <slug> <script.txt>` (from this folder). Use a short lowercase slug. It sets the script's ending to
   the take's two CTA lines (rule 9: the exports keep one each) and prints the comment word.
2. **Plan the edit** on paper first, one zone per beat (a beat = one or two sentences): what Claude does on the key
   word, what pixel Samin does, the proof shown, the meme, the mood, and the 4-5 box windows from `face_sheet.jpg`.
   Gather real proof (the repo page, the product's own screens) with the browser tools into `work/<slug>/img/`; memes
   from `~/SaminOS/Projects/reel-engine/library/memes` (`reel memes <words>`), image sequences as `img/memes/<id>/001.jpg..`.
3. **Write `work/<slug>/v2/sky_dynamic/short.py`** from the template: `END` (from new.mjs), `BEATS`, `MODELS`-style
   data, the zones `Z1`..`Zn` and `SCENES`, the HUD overlays for the box windows, `SHOWN` (the last window starts on the export's CTA), `CTA_WORD`, `CTA` per `VARIANT` (rule 9), `BOXJSON["head"]` (matte.sh
   prints it), the Claude choreography in `JS` and pixel Samin in `SAM`. Pin every time to a spoken word in `words.json`.
   Keep OVERFLOW's helpers (`modeBox`, `modeWorld`, `camF`, `playMeme`, `burstAt`, `pop`) and patterns.
4. **Retime `work/<slug>/mix.json`**: the drop on the hook's key word, a whoosh on every zone change, pops on lists,
   punches on hits, meme sounds where the memes show, `music.cuts` only for the half-second before the biggest hit.
5. **Stills**: `python3 work/<slug>/v2/sky_dynamic/short.py stills <t> <t> ...` from `CE`, about one per second, and look
   at every one: both sprites visible and doing something, titles clear of each other, nothing important behind his box,
   no text cut off. Fix, repeat.
6. `node tools/finish.mjs <slug>`, then check the contact sheet, a crop of the box at each window (hair over the line,
   face normal), and that the bed never drops out. Show the video in chat
   (`![](/private/tmp/claude-501/show/<slug>.mp4)`) with the sheet. Never post it.

## Known gaps

- `skies.py` (the sky recolours for trial reels) does not recolour the GBA palette yet.
- The box frame is drawn by the page and his face by ffmpeg afterwards, so nothing on the page can sit over the box
  while he is shown (the sprites stand on its edge, which is above it).
- The bed is copyrighted: Instagram may mute or flag a reel. Samin chose to keep it (Dec 4).
