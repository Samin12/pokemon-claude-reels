#!/bin/bash
# Cut him out of every frame of the face video (Apple Vision person segmentation, the reel engine's matte binary),
# then measure where his head sits, for box.json "head".
#   tools/matte.sh <face.mp4>        -> <face>.mask.mp4 next to it (~1 min for 45 s)
set -euo pipefail
FACE="$1"; MASK="${FACE%.*}.mask.mp4"
ENGINE="$HOME/SaminOS/Projects/reel-engine"; BIN="$ENGINE/.build/matte"
[ -x "$BIN" ] || { mkdir -p "$(dirname "$BIN")"; swiftc -O "$ENGINE/tools/matte.swift" -o "$BIN"; }
IFS=x read W H < <(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0:s=x "$FACE")
N=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 "$FACE")
"$BIN" "$FACE" "$W" "$H" 2>/dev/null | ffmpeg -v error -y -f rawvideo -pix_fmt gray -s "${W}x${H}" -r 30 -i - \
  -vf "tmix=frames=2,lut=y='clip((val-70)*255/110,0,255)',gblur=sigma=1.1,format=yuv420p" -frames:v "$N" \
  -c:v libx264 -preset veryfast -crf 10 -pix_fmt yuv420p "$MASK"
echo "mask: $MASK ($N frames)"
# head top and centre at 2 s, from a 1/5-size copy of the mask
ffmpeg -v error -ss 2 -i "$MASK" -frames:v 1 -vf "scale=iw/5:ih/5" -f rawvideo -pix_fmt gray - | python3 -I -c "
import sys; b=sys.stdin.buffer.read(); W=$W//5; H=len(b)//W
for y in range(H):
    xs=[x for x in range(W) if b[y*W+x]>128]
    if len(xs)>3: print(f'head: top y={y*5}, centre x={(xs[0]+xs[-1])*5//2}  (box.json head = [{(xs[0]+xs[-1])*5//2}, {y*5}])'); break"
