// Render a Pokemon Claude reel end to end once its short.py is written: page build + stills check -> HyperFrames
// render -> his box -> the mix -> delivered.
//   node tools/finish.mjs <slug>        (~1.5 min per export for a 45 s reel)
// Two exports per reel, one CTA each [Samin, Dec 4, 2026]: when <slug> is a TAKE (voiced with both "Comment WORD for the
// guide." and "Follow for more ..."), it is cut into <slug>-ig (Instagram, ends on the comment ask) and <slug>-yt (YouTube,
// ends on follow for more) with the reel engine's tools/variants.mjs (voice, face, mask, words, cut in the silences next to
// the dropped line), and each is rendered. The spec reads its export from the slug (VARIANT = "yt" for "-yt", else "ig").
// Delivers <claude-edit>/out/<slug>-ig_pokemon.mp4 and -yt_pokemon.mp4, phone-friendly copies and contact sheets in
// /private/tmp/claude-501/show/. A slug that already ends in -ig / -yt (or has only one CTA) renders as it is.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const SKILL = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const CE = process.env.CLAUDE_EDIT_ROOT || path.join(os.homedir(), 'SaminOS/Projects/chase-reel-skill/from-skool/claude-edit');
const ENGINE = path.join(os.homedir(), 'SaminOS/Projects/reel-engine');
const slug = process.argv[2];
if (!slug) { console.error('usage: node tools/finish.mjs <slug>'); process.exit(2); }
const run = (cmd, args, cwd) => execFileSync(cmd, args, { cwd, stdio: 'inherit' });

function finishOne(s) {
  const W = path.join(CE, 'work', s), P = path.join(W, 'v2/sky_dynamic');
  // the sound plan, pinned to this export's words (a spec with a mixjson command; otherwise its mix.json as written)
  if (/["']mixjson["']/.test(fs.readFileSync(path.join(P, 'short.py'), 'utf8'))) run('python3', [path.join(P, 'short.py'), 'mixjson'], CE);
  run('python3', [path.join(P, 'short.py'), 'check'], CE);              // builds the page and box.json, HyperFrames check
  fs.mkdirSync(path.join(P, 'renders'), { recursive: true });
  const raw = path.join(P, 'renders', `${s}_raw.mp4`), boxed = path.join(P, 'renders', `${s}_boxed.mp4`);
  run('npx', ['--yes', 'hyperframes@0.9.13', 'render', '-o', raw], P);
  run('node', [path.join(SKILL, 'tools/finish_box.mjs'), raw, boxed, '--box', path.join(P, 'box.json'),
    '--face', path.join(W, 'assets/face_full.mp4'), '--mask', path.join(W, 'assets/face_full.mask.mp4')]);
  fs.mkdirSync(path.join(CE, 'out'), { recursive: true });
  const out = path.join(CE, 'out', `${s}_pokemon.mp4`);
  run('node', [path.join(SKILL, 'tools/mix.mjs'), W, boxed, out]);
  const show = '/private/tmp/claude-501/show';
  fs.mkdirSync(show, { recursive: true });
  fs.copyFileSync(out, path.join(show, `${s}.mp4`));
  run('ffmpeg', ['-v', 'error', '-y', '-i', out, '-vf', 'fps=1/2.2,scale=180:-1,tile=10x2', '-frames:v', '1', path.join(show, `${s}-sheet.jpg`)]);
  console.log(`[finish] ${out}\n  show: ${show}/${s}.mp4  sheet: ${show}/${s}-sheet.jpg`);
  return out;
}

// a take has both CTA lines at its end: cut the two exports from it
const W = path.join(CE, 'work', slug);
const lines = fs.readFileSync(path.join(W, 'script.txt'), 'utf8').trim().split(/\n\s*\n/).map((p) => p.trim());
const comment = lines.find((p) => /^comment\b/i.test(p)), follow = lines.find((p) => /^follow\b.*\bfor more\b/i.test(p));
if (/-(ig|yt)$/.test(slug) || !comment || !follow) finishOne(slug);
else {
  for (const [v, drop] of [['ig', follow], ['yt', comment]]) {
    const vs = `${slug}-${v}`;
    run('node', [path.join(ENGINE, 'tools/variants.mjs'), W, path.join(CE, 'work', vs), '--copy', '--drop', drop,
      '--audio', 'voice_stable.wav', '--audio', 'assets/voice.m4a', '--video', 'assets/face_full.mp4', '--video', 'assets/face_full.mask.mp4',
      '--words', 'words.json', '--fps', '30']);
    fs.writeFileSync(path.join(CE, 'work', vs, 'script.txt'), lines.filter((p) => p !== drop).join('\n\n') + '\n');
    finishOne(vs);
  }
}
