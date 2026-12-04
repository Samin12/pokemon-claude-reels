// Render a Pokemon Claude reel end to end once its short.py is written: page build + stills check -> HyperFrames
// render -> his box -> the mix -> delivered.
//   node tools/finish.mjs <slug>        (~1.5 min for a 45 s reel)
// Delivers <claude-edit>/out/<slug>_pokemon.mp4, a phone-friendly copy and contact sheet in /private/tmp/claude-501/show/.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const SKILL = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const CE = process.env.CLAUDE_EDIT_ROOT || path.join(os.homedir(), 'SaminOS/Projects/chase-reel-skill/from-skool/claude-edit');
const slug = process.argv[2];
if (!slug) { console.error('usage: node tools/finish.mjs <slug>'); process.exit(2); }
const W = path.join(CE, 'work', slug), P = path.join(W, 'v2/sky_dynamic');
const run = (cmd, args, cwd) => execFileSync(cmd, args, { cwd, stdio: 'inherit' });

run('python3', [path.join(P, 'short.py'), 'check'], CE);               // builds the page and box.json, HyperFrames check
fs.mkdirSync(path.join(P, 'renders'), { recursive: true });
const raw = path.join(P, 'renders', `${slug}_raw.mp4`), boxed = path.join(P, 'renders', `${slug}_boxed.mp4`);
run('npx', ['--yes', 'hyperframes@0.9.13', 'render', '-o', raw], P);
run('node', [path.join(SKILL, 'tools/finish_box.mjs'), raw, boxed, '--box', path.join(P, 'box.json'),
  '--face', path.join(W, 'assets/face_full.mp4'), '--mask', path.join(W, 'assets/face_full.mask.mp4')]);
fs.mkdirSync(path.join(CE, 'out'), { recursive: true });
const out = path.join(CE, 'out', `${slug}_pokemon.mp4`);
run('node', [path.join(SKILL, 'tools/mix.mjs'), W, boxed, out]);
const show = '/private/tmp/claude-501/show';
fs.mkdirSync(show, { recursive: true });
fs.copyFileSync(out, path.join(show, `${slug}.mp4`));
run('ffmpeg', ['-v', 'error', '-y', '-i', out, '-vf', 'fps=1/2.2,scale=180:-1,tile=10x2', '-frames:v', '1', path.join(show, `${slug}-sheet.jpg`)]);
console.log(`[finish] ${out}\n  show: ${show}/${slug}.mp4  sheet: ${show}/${slug}-sheet.jpg`);
