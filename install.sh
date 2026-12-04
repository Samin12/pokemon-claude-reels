#!/bin/bash
# Wire this skill into the claude-edit sky engine and the agent skill folders. Safe to run again.
set -euo pipefail
S="$(cd "$(dirname "$0")" && pwd)"
CE="${CLAUDE_EDIT_ROOT:-$HOME/SaminOS/Projects/chase-reel-skill/from-skool/claude-edit}"
SKY="$CE/templates/ivory/build_kit/looks/sky"
[ -d "$SKY" ] || { echo "no claude-edit sky look at $SKY (set CLAUDE_EDIT_ROOT)"; exit 1; }
# 1. the GBA finish lives here; the engine reads it through a link
ln -sfn "$S/engine/gba.py" "$SKY/gba.py"
# 2. plus.prep applies it to every sky+ short (a 6-line hook; re-applied if a pull of Chase's repo dropped it)
if ! grep -q "import gba" "$SKY/plus.py"; then (cd "$CE" && git apply "$S/engine/plus-hook.patch") && echo "plus.py hook applied"; fi
# 3. the skill, for Claude Code and the hub
for d in "$HOME/.claude/skills" "$HOME/.claude-hub/skills"; do [ -d "$d" ] && ln -sfn "$S" "$d/pokemon-claude-reels"; done
chmod +x "$S/tools/matte.sh"
# 4. the music bed (copyrighted, so not in git): the Hoenn theme he picked
BED="$S/assets/music/hoenn-bed.mp3"
if [ ! -s "$BED" ]; then
  D="$(mktemp -d)"; yt-dlp --no-update -x --audio-format mp3 --audio-quality 0 -o "$D/bed.%(ext)s" "https://www.youtube.com/watch?v=WViR2zZ-pfA" && mv "$D/bed.mp3" "$BED" && echo "music bed downloaded"
fi
echo "pokemon-claude-reels wired: $SKY/gba.py -> $S/engine/gba.py"
