// Start a Pokemon Claude reel from a script: the work folder, his voice, word timings, his HeyGen face, the cut-out.
//   node tools/new.mjs <slug> <script.txt>        (~5-8 min, most of it HeyGen; safe to run again, it skips what exists)
// Writes <claude-edit>/work/<slug>/: script.txt, voice_stable.wav, assets/voice.m4a, words.json, avatar_stable.mp4,
// assets/face_full.mp4 (+ .mask.mp4), img/ (logos, memes), v2/sky_dynamic/short.py (the template) and mix.json.
// Voice: his ElevenLabs PVC clone, steady settings, best of up to 4 takes by Whisper match. Face: HeyGen Avatar 6
// digital twin, motion_expressiveness "less" (the stable, normal face he approved on Dec 4).
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import crypto from 'node:crypto';
import { execFileSync } from 'node:child_process';

const SKILL = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const CE = process.env.CLAUDE_EDIT_ROOT || path.join(os.homedir(), 'SaminOS/Projects/chase-reel-skill/from-skool/claude-edit');
const ENGINE = path.join(os.homedir(), 'SaminOS/Projects/reel-engine');
const WHISPER_MODEL = path.join(os.homedir(), '.cache/whisper/ggml-large-v3-turbo.bin');
const ELEVEN_VOICE = 'WL8s37ouQlTd2AMUvQFy';                 // Samin Voice Clone 1 (PVC)
const HEYGEN_LOOK = '441f8b537ff742a2905bce3e8bfd4b9e';      // his digital twin look, never the photo avatar

const [slug, scriptIn] = process.argv.slice(2);
if (!slug || !scriptIn) { console.error('usage: node tools/new.mjs <slug> <script.txt>'); process.exit(2); }
const W = path.join(CE, 'work', slug);
const sh = (cmd, args, o = {}) => execFileSync(cmd, args, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'], ...o });
const probeDur = (f) => +sh('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).trim();
const log = (m) => console.log(`[new ${slug}] ${m}`);

for (const d of ['assets', 'img/memes', 'img/logos', 'v2/sky_dynamic']) fs.mkdirSync(path.join(W, d), { recursive: true });
// two exports per reel, one CTA each [Samin, Dec 4, 2026]: Instagram ends on "Comment WORD for the guide.", YouTube on a
// follow-for-more line ("Follow for more AI tools like this."). This take is voiced once with both lines (the reel engine's
// ctas.mjs writes them in, keeps the script's comment word and follow line, drops the retired copy-the-link line);
// tools/finish.mjs cuts the two exports from it.
const { ensureCtas } = await import(path.join(ENGINE, 'tools/ctas.mjs'));
const cta = ensureCtas(fs.readFileSync(scriptIn, 'utf8'), slug);
if (cta.changed) log(`script: ending set to the two CTAs (comment word ${cta.word})`);
fs.writeFileSync(path.join(W, 'script.txt'), cta.script);
const script = fs.readFileSync(path.join(W, 'script.txt'), 'utf8').replace(/\s*\n\s*/g, ' ').trim();

// the template spec and mix plan (never overwrite a spec already being edited)
const spec = path.join(W, 'v2/sky_dynamic/short.py');
if (!fs.existsSync(spec)) fs.copyFileSync(path.join(SKILL, 'template/short.py'), spec);
if (!fs.existsSync(path.join(W, 'mix.json'))) fs.copyFileSync(path.join(SKILL, 'template/mix.json'), path.join(W, 'mix.json'));
// brand logos are shared; memes are picked per reel from the reel engine library (see SKILL.md)
const logos = path.join(SKILL, 'assets/logos');
for (const f of fs.readdirSync(logos)) if (!fs.existsSync(path.join(W, 'img/logos', f))) fs.copyFileSync(path.join(logos, f), path.join(W, 'img/logos', f));

// 1. voice
function scriptMatch(a0, b0) {
  const words = (t) => t.toLowerCase().replace(/['’‘]/g, '').replace(/[^a-z0-9 ]/g, ' ').split(/\s+/).filter(Boolean);
  const a = words(a0), b = words(b0);
  let prev = new Array(b.length + 1).fill(0);
  for (const x of a) { const cur = [0]; for (let j = 0; j < b.length; j++) cur.push(x === b[j] ? prev[j] + 1 : Math.max(prev[j + 1], cur[j])); prev = cur; }
  return prev[b.length] / a.length;
}
const voiceWav = path.join(W, 'voice_stable.wav');
if (!fs.existsSync(voiceWav)) {
  const key = process.env.ELEVENLABS_API_KEY || sh('security', ['find-generic-password', '-s', 'ElevenLabs API key (PVC)', '-w']).trim();
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'pcr-voice-'));
  let best = null;
  for (let k = 1; k <= 4; k++) {
    const r = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${ELEVEN_VOICE}?output_format=mp3_44100_192`, {
      method: 'POST', headers: { 'xi-api-key': key, 'content-type': 'application/json' },
      body: JSON.stringify({ text: script, model_id: 'eleven_v4', voice_settings: { stability: 0.78, similarity_boost: 0.88, style: 0.0, use_speaker_boost: true } }),
    });
    if (!r.ok) throw new Error(`ElevenLabs ${r.status}: ${(await r.text()).slice(0, 300)}`);
    const raw = path.join(W, `voice_take${k}.mp3`); fs.writeFileSync(raw, Buffer.from(await r.arrayBuffer()));
    const tight = path.join(tmp, `t${k}.wav`);
    sh('ffmpeg', ['-v', 'error', '-y', '-i', raw, '-af', 'silenceremove=start_periods=1:start_threshold=-42dB:stop_periods=-1:stop_duration=0.40:stop_threshold=-42dB:stop_silence=0.28,atempo=1.04,apad=pad_dur=0.55', '-ar', '48000', '-ac', '1', tight]);
    const len = probeDur(tight); let heard = '';
    for (let s0 = 0; s0 < len - 0.5; s0 += 10.5) {
      const w16 = path.join(tmp, `t${k}-${s0}.wav`);
      sh('ffmpeg', ['-v', 'error', '-y', '-ss', String(s0), '-t', '12', '-i', tight, '-ar', '16000', '-ac', '1', w16]);
      heard += ' ' + sh('whisper-cli', ['-m', WHISPER_MODEL, '-f', w16, '-np', '-nt']).replace(/\s+/g, ' ');
    }
    const score = scriptMatch(script, heard);
    log(`voice take ${k}: ${len.toFixed(1)}s, ${(score * 100).toFixed(1)}% of the script heard`);
    if (!best || score > best.score) best = { k, score, tight };
    if (best.score >= 0.97) break;
  }
  fs.copyFileSync(best.tight, voiceWav);
}
sh('ffmpeg', ['-v', 'error', '-y', '-i', voiceWav, '-ar', '48000', '-ac', '1', '-c:a', 'aac', '-b:a', '256k', path.join(W, 'assets/voice.m4a')]);
const DUR = probeDur(voiceWav);
log(`voice ${DUR.toFixed(2)}s`);

// 2. word timings (the reel engine's transcribe: Whisper + DTW + the script's spelling)
if (!fs.existsSync(path.join(W, 'words.json'))) {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'pcr-words-'));
  sh('ffmpeg', ['-v', 'error', '-y', '-f', 'lavfi', '-i', `color=c=black:s=64x64:r=30:d=${DUR}`, '-i', voiceWav, '-c:v', 'libx264', '-preset', 'ultrafast', '-c:a', 'aac', '-shortest', path.join(tmp, 'avatar.mp4')]);
  fs.copyFileSync(path.join(W, 'script.txt'), path.join(tmp, 'script.txt'));
  fs.writeFileSync(path.join(tmp, 'reel.json'), JSON.stringify({ face: { src: 'avatar.mp4' } }));
  sh('node', [path.join(ENGINE, 'tools/reel.mjs'), 'transcribe', tmp]);
  const words = JSON.parse(fs.readFileSync(path.join(tmp, 'words.json'), 'utf8')).map((x) => ({ text: x.w, start: x.start, end: x.end }));
  fs.writeFileSync(path.join(W, 'words.json'), JSON.stringify(words, null, 1));
  log(`${words.length} words timed`);
}

// 3. his face: HeyGen Avatar 6, steady
const avatar = path.join(W, 'avatar_stable.mp4');
if (!fs.existsSync(avatar)) {
  const key = process.env.HEYGEN_API_KEY || sh('security', ['find-generic-password', '-s', 'HeyGen API key', '-a', 'samin@aianswer.us', '-w']).trim();
  const hg = async (p, init = {}) => {
    const r = await fetch(`https://api.heygen.com${p}`, { ...init, headers: { 'x-api-key': key, 'content-type': 'application/json', ...(init.headers || {}) } });
    const b = await r.json().catch(() => ({})); if (!r.ok) throw new Error(`HeyGen ${r.status}: ${JSON.stringify(b).slice(0, 400)}`); return b.data ?? b;
  };
  const metaPath = path.join(W, 'heygen.json');
  const meta = fs.existsSync(metaPath) ? JSON.parse(fs.readFileSync(metaPath, 'utf8')) : {};
  if (!meta.video_id) {
    if (!meta.audio_asset_id) {
      const form = new FormData();
      form.append('file', new Blob([fs.readFileSync(voiceWav)], { type: 'audio/wav' }), 'voice.wav');
      const r = await fetch('https://api.heygen.com/v3/assets', { method: 'POST', headers: { 'x-api-key': key }, body: form });
      const b = await r.json().catch(() => ({})); if (!r.ok) throw new Error(`HeyGen upload ${r.status}: ${JSON.stringify(b).slice(0, 300)}`);
      meta.audio_asset_id = (b.data ?? b).asset_id ?? (b.data ?? b).id;
    }
    const d = await hg('/v3/videos', { method: 'POST', headers: { 'idempotency-key': crypto.randomUUID() }, body: JSON.stringify({
      type: 'avatar', avatar_id: HEYGEN_LOOK, audio_asset_id: meta.audio_asset_id, aspect_ratio: 'auto', resolution: '1080p',
      engine: { type: 'heygen-avatar-6', motion_expressiveness: 'less' }, title: `pokemon-${slug}` }) });
    meta.video_id = d.video_id ?? d.id; meta.created = new Date().toISOString();
    fs.writeFileSync(metaPath, JSON.stringify(meta, null, 2));
    log(`HeyGen video ${meta.video_id} started`);
  }
  for (;;) {
    const v = await hg(`/v3/videos/${meta.video_id}`);
    if (v.status === 'completed') { fs.writeFileSync(avatar, Buffer.from(await (await fetch(v.video_url)).arrayBuffer())); break; }
    if (v.status === 'failed') throw new Error(`HeyGen failed: ${JSON.stringify(v.error || v).slice(0, 300)}`);
    log(`HeyGen ${v.status}...`); await new Promise((r) => setTimeout(r, 15000));
  }
}
const face = path.join(W, 'assets/face_full.mp4');
if (!fs.existsSync(face)) sh('ffmpeg', ['-v', 'error', '-y', '-i', avatar, '-t', String(DUR), '-vf', 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30', '-g', '30', '-an', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', face]);

// 4. the cut-out and his head position
if (!fs.existsSync(face.replace(/\.mp4$/, '.mask.mp4'))) execFileSync(path.join(SKILL, 'tools/matte.sh'), [face], { stdio: 'inherit' });
// a sheet of his face every 0.2 s, to pick box windows where his face is normal
sh('ffmpeg', ['-v', 'error', '-y', '-i', face, '-vf', 'fps=5,crop=1080:900:0:250,scale=120:-1,tile=20x12', '-frames:v', '1', path.join(W, 'face_sheet.jpg')]);
log(`ready: ${W} (END = ${DUR.toFixed(2)}; read face_sheet.jpg (5 frames a second, rows of 4 s) before choosing SHOWN)`);
