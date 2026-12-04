// Draws him into his box on a rendered pixel-world reel, the Cloudflare-reel way: his real room inside the box, his
// cut-out hair rising over the box's top line. The page draws the box frame (#pbox); box.json (written by short.py)
// says where and when.
//   node finish_box.mjs <raw.mp4> <out.mp4> --box <box.json> --face <face.mp4> --mask <face.mask.mp4>
// box.json: { shown: [[t0, t1], ...], inner: [x0, y0, x1, y1], pop: px of hair over the line, scale, head: [x, y] }
//   head = his head's top-centre in the face video (measure it on the mask); scale 0.72 matches the Cloudflare framing.
import fs from 'node:fs';
import { execFileSync } from 'node:child_process';

const argv = process.argv.slice(2);
const opt = (k) => { const i = argv.indexOf(k); if (i < 0 || !argv[i + 1]) { console.error(`missing ${k}`); process.exit(2); } return argv[i + 1]; };
const [raw, out] = argv;
const box = JSON.parse(fs.readFileSync(opt('--box'), 'utf8'));
const FACE = opt('--face'), MASK = opt('--mask');

const [x0, y0, x1, y1] = box.inner;
// overlay on a 4:2:0 frame rounds x/y to even numbers: an odd pop left a 1 px slice of the box's white border showing
// through his hair. Keep it even, and run the hair layer 4 px down over the room (same pixels) so the seam never shows.
const pop = box.pop + (box.pop % 2), s = box.scale ?? 1, SEAM = 4;
const w = x1 - x0, h = y1 - y0;
const cx = (x0 + x1) / 2;
const ox = Math.round(cx - box.head[0] * s), oy = Math.round(y0 - pop - box.head[1] * s);
const sx = x0 - ox, syRoom = y0 - oy, syPop = y0 - pop - oy;
if (sx < 0 || syPop < 0) { console.error(`the face does not cover the box (crop ${sx},${syPop}): lower scale or pop`); process.exit(1); }
const en = box.shown.map(([a, b]) => `between(t,${a},${b - 0.001})`).join('+');
const sc = s === 1 ? '' : `scale=iw*${s}:ih*${s},`;

const fc = [
  `[1:v]${sc}split[f1][f2]`,
  `[f1]crop=${w}:${h}:${sx}:${syRoom}[room]`,
  // the hair edge comes out of Vision half see-through: firm it up, or the box's top line shows through his hair
  `[2:v]${sc}format=gray,crop=${w}:${pop + SEAM}:${sx}:${syPop},lut=y='clip((val-60)*2.4,0,255)'[m]`,
  `[f2]crop=${w}:${pop + SEAM}:${sx}:${syPop},format=rgba[hd]`,
  `[hd][m]alphamerge[pop]`,
  `[0:v][room]overlay=${x0}:${y0}:enable='${en}'[a]`,
  `[a][pop]overlay=${x0}:${y0 - pop}:enable='${en}',format=yuv420p[v]`,
].join(';');
execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', raw, '-i', FACE, '-i', MASK, '-filter_complex', fc,
  '-map', '[v]', '-map', '0:a?', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-c:a', 'copy', '-movflags', '+faststart', out], { stdio: 'inherit' });
console.log(`[box] him drawn into ${box.shown.length} stretches (face at ${ox},${oy}, scale ${s}) -> ${out}`);
