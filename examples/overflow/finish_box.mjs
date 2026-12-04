// Draws him into his box on the rendered reel, the Cloudflare-reel way: his real room inside the box, and his cut-out
// hair rising over the box's top line. The box frame itself is drawn by the page (#pbox); box.json says where and when.
//   node finish_box.mjs <raw.mp4> <out.mp4>
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const W = path.dirname(new URL(import.meta.url).pathname);
const [raw, out] = process.argv.slice(2);
const box = JSON.parse(fs.readFileSync(path.join(W, 'v2/sky_dynamic/box.json'), 'utf8'));
const FACE = path.join(W, 'assets/face_full.mp4');
const MASK = path.join(W, 'assets/face_full.mask.mp4');      // Apple Vision person matte, every frame

const [x0, y0, x1, y1] = box.inner;
const w = x1 - x0, h = y1 - y0, pop = box.pop;
const cx = (x0 + x1) / 2;
// place the face so his head top sits `pop` px over the line and his head is centred in the box
const ox = Math.round(cx - box.head[0] * box.scale), oy = Math.round(y0 - pop - box.head[1] * box.scale);
const sx = x0 - ox, syRoom = y0 - oy, syPop = y0 - pop - oy;
const en = box.shown.map(([a, b]) => `between(t,${a},${b - 0.001})`).join('+');
const scale = box.scale === 1 ? '' : `scale=iw*${box.scale}:ih*${box.scale},`;

const fc = [
  `[1:v]${scale}split[f1][f2]`,
  `[f1]crop=${w}:${h}:${sx}:${syRoom}[room]`,
  `[2:v]${scale}format=gray,crop=${w}:${pop}:${sx}:${syPop}[m]`,
  `[f2]crop=${w}:${pop}:${sx}:${syPop},format=rgba[hd]`,
  `[hd][m]alphamerge[pop]`,
  `[0:v][room]overlay=${x0}:${y0}:enable='${en}'[a]`,
  `[a][pop]overlay=${x0}:${y0 - pop}:enable='${en}',format=yuv420p[v]`,
].join(';');
execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', raw, '-i', FACE, '-i', MASK, '-filter_complex', fc,
  '-map', '[v]', '-map', '0:a?', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-c:a', 'copy', '-movflags', '+faststart', out], { stdio: 'inherit' });
console.log(`[box] him drawn into ${box.shown.length} stretches (face at ${ox},${oy}) -> ${out}`);
