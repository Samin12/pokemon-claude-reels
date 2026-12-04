# Pokemon Claude Reels

Give it a script and it makes a 35-45 second Instagram reel set in an 8-bit handheld-RPG town. The pixel Claude
mascot and an 8-bit Samin act the script out together across a side-scrolling level. The real Samin shows up only in a
framed box at the bottom of the screen, with his hair over the box's top line.

![OVERFLOW, frames across the reel](docs/hero.jpg)

![The first 7 seconds](docs/preview.gif)

The first reel made this way is **OVERFLOW** (Dec 4, 2026): a free LLM API that keeps Claude Code running when you hit your limit.

![OVERFLOW contact sheet, one frame every 2.2 s](docs/contact-sheet.jpg)

## What it looks like

**One pixel world, the whole frame.** The world is a light blue sky with puffy outlined clouds, round shaded trees,
small tiled-roof houses, flowers on the grass and a tall-grass ground. All of it is original tiles. Titles, cards and
captions are drawn as handheld dialog boxes.

**Claude and pixel Samin work together.** Claude makes each change happen on the key word: he pulls the lever,
ground-pounds the big number and carries the handoff note across. Pixel Samin is next to him in every scene. He waves,
points at the proof, types, cheers and shrugs at the 429.

![Pixel Samin and Claude](docs/sprites.jpg)

**They use the edges.** When Samin's box comes up, both characters hop onto its top edge to stand, sit or get
flattened, and drop back to the grass when it goes.

| Hopping onto the box | Flattened on the 429 |
|---|---|
| ![On the box edge](docs/box-edges.jpg) | ![Sitting and flattened on the edge](docs/limit-perch.jpg) |

**Samin never goes full screen.** He appears in a centred framed box at the bottom: his room inside, his cut-out hair
over the top line, and only for a few short windows chosen where his face looks normal.

**Two exports, one CTA each.** The Instagram export ends on "Comment WORD for the guide"; the YouTube export ends on
"Follow for more AI tools like this" (pixel Samin presses a FOLLOW button on his profile card). Everything before the CTA
is the same. The take is voiced once with both lines and `finish.mjs` cuts the two exports from it.

**Sound.** The bed is the Hoenn Pokemon theme and it plays straight through. There's a bass drop on the hook's key word,
whooshes between scenes, and meme sounds on the punchlines. The mix is mastered to -14 LUFS.

## Make one

```bash
./install.sh                                   # once per machine (links the engine, fetches the music bed)
node tools/new.mjs <slug> script.txt           # voice clone, word timings, HeyGen face, cut-out  (~5-8 min)
# write work/<slug>/v2/sky_dynamic/short.py from template/short.py: one zone per beat, the choreography
node tools/finish.mjs <slug>                   # render, box, mix -> out/<slug>_pokemon.mp4  (~3.5 min)
```

`SKILL.md` has the full rules and steps for an agent. Tell any Claude thread "make a Pokemon Claude reel of this
script" and it runs all of it.

## What's in here

| Path | What it is |
|---|---|
| `SKILL.md` | The skill: the locked look and the steps |
| `engine/gba.py` | The handheld finish for the sky+ engine: sprite outlines and shading, the world tiles, the dialog-box text, the 8-bit Samin sprite |
| `tools/new.mjs` | Script in -> voice, words, face, cut-out, face sheet, starter spec |
| `tools/finish.mjs` | Render -> box -> mix -> delivered MP4 and contact sheet |
| `tools/finish_box.mjs` | Draws his room into the box and his hair over its top line |
| `tools/mix.mjs` | Voice + bed + cues from `mix.json`, mastered |
| `tools/matte.sh` | Apple Vision cut-out of the face video |
| `template/` | The starting spec and mix plan (OVERFLOW's) |
| `examples/overflow/` | OVERFLOW's spec and mix plan |

It runs on the sky+ side-scroller engine in the `claude-edit` checkout (HyperFrames 0.9.13), the reel engine's matte
binary and SFX library, ElevenLabs (his voice clone) and HeyGen (Avatar 6).

The music bed is copyrighted, so it is not in this repo; `install.sh` downloads it. Instagram may mute or flag a reel
that uses it.
