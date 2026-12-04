// The sound of a Pokemon Claude reel: his voice, the chiptune bed straight through, SFX and meme sounds on the beats,
// mastered to -14 LUFS / -1.5 dBTP, laid onto the boxed picture.
//   node tools/mix.mjs <work dir> <picture.mp4> <out.mp4>
// <work>/mix.json: { "music": { "file": "<path, default the skill's Hoenn bed>", "startFrom": 2.56, "lufs": -28.8,
//   "cuts": [[37.82, 38.30]] }, "events": [ { "at": 0.64, "sfx": "lib_bass_drop", "vol": 0.72 },
//   { "at": 7.48, "meme": "anime_wow", "vol": 0.16, "dur": 1.45, "ss": 0 } ] }
//   sfx names come from the reel engine's sfx/ folder, memes from its library/memes/sound/.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync, spawnSync } from 'node:child_process';

const SKILL = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const ENGINE = path.join(os.homedir(), 'SaminOS/Projects/reel-engine');
const [W, picture, out] = process.argv.slice(2);
if (!W || !picture || !out) { console.error('usage: node tools/mix.mjs <work dir> <picture.mp4> <out.mp4>'); process.exit(2); }
const plan = JSON.parse(fs.readFileSync(path.join(W, 'mix.json'), 'utf8'));
const sh = (cmd, args) => execFileSync(cmd, args, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
const DUR = +sh('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', picture]).trim();
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'pcr-mix-'));
function measure(file) {
  const err = spawnSync('ffmpeg', ['-hide_banner', '-i', file, '-af', 'ebur128=peak=true', '-f', 'null', '-'], { encoding: 'utf8' }).stderr || '';
  const i = [...err.matchAll(/I:\s+(-?[\d.]+)\s+LUFS/g)].at(-1), p = [...err.matchAll(/Peak:\s+(-?[\d.]+)\s+dBFS/g)].at(-1);
  return { lufs: i ? +i[1] : NaN, tp: p ? +p[1] : NaN };
}
const sfx = (n) => [path.join(ENGINE, 'sfx', `${n}.mp3`), path.join(ENGINE, 'work/overflow-v11/sfx', `${n}.mp3`)].find((f) => fs.existsSync(f)) ?? (() => { throw new Error(`no sfx ${n}`); })();
const meme = (n) => [path.join(ENGINE, 'library/memes/sound', `${n}.mp3`)].find((f) => fs.existsSync(f)) ?? (() => { throw new Error(`no meme sound ${n}`); })();

// voice, levelled to -14.2 LUFS with the house de-ess shelf
const voice = path.join(tmp, 'voice.wav');
sh('ffmpeg', ['-v', 'error', '-y', '-i', path.join(W, 'voice_stable.wav'), '-t', String(DUR), '-af', 'highshelf=f=6000:g=-4', '-ar', '48000', '-ac', '2', voice]);
const vGain = -14.2 - measure(voice).lufs;

// the bed: the Hoenn theme by default (Samin, Dec 4: "just keep the Pokemon track"), straight through
const m = plan.music ?? {};
const musicFile = m.file ?? path.join(SKILL, 'assets/music/hoenn-bed.mp3');
if (!fs.existsSync(musicFile)) throw new Error(`no music bed at ${musicFile}: run install.sh (it downloads the Hoenn bed)`);
const mRaw = path.join(tmp, 'm_raw.wav');
sh('ffmpeg', ['-v', 'error', '-y', '-ss', String(m.startFrom ?? 2.56), '-t', String(DUR), '-i', musicFile, '-ar', '48000', '-ac', '2', mRaw]);
const mLin = 10 ** (((m.lufs ?? -28.8) - measure(mRaw).lufs) / 20);
const vol = (m.cuts ?? []).reduceRight((acc, [a, b]) => `if(between(t,${a},${b}),0,${acc})`, mLin.toFixed(4));
const music = path.join(tmp, 'music.wav');
sh('ffmpeg', ['-v', 'error', '-y', '-i', mRaw, '-af', `bass=g=2:f=110,volume='${vol}':eval=frame,afade=t=in:st=0:d=0.08,afade=t=out:st=${(DUR - 0.65).toFixed(2)}:d=0.65`, '-ar', '48000', '-ac', '2', music]);

// events
const inputs = ['-i', voice, '-i', music];
const fc = [`[0:a]volume=${vGain.toFixed(2)}dB,apad=whole_dur=${DUR}[v0]`, `[1:a]apad=whole_dur=${DUR}[m0]`];
const labels = ['[v0]', '[m0]'];
(plan.events ?? []).forEach((e, i) => {
  if (e.ss) inputs.push('-ss', String(e.ss));
  if (e.dur) inputs.push('-t', String(e.dur));
  inputs.push('-i', e.file ?? (e.sfx ? sfx(e.sfx) : meme(e.meme)));
  const ms = Math.max(0, Math.round(e.at * 1000));
  const fade = e.dur ? `,afade=t=out:st=${Math.max(0, e.dur - 0.08).toFixed(2)}:d=0.08` : '';
  fc.push(`[${i + 2}:a]aresample=48000,aformat=channel_layouts=stereo,volume=${e.vol ?? 0.25}${fade},adelay=${ms}|${ms}[e${i}]`);
  labels.push(`[e${i}]`);
});
fc.push(`${labels.join('')}amix=inputs=${labels.length}:duration=first:dropout_transition=0:normalize=0,atrim=0:${DUR}[out]`);
const mix = path.join(tmp, 'mix.wav');
sh('ffmpeg', ['-v', 'error', '-y', ...inputs, '-filter_complex', fc.join(';'), '-map', '[out]', '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s24le', mix]);

// master: static gain + true-peak limiter, no loudnorm pumping
let gain = -14.0 - measure(mix).lufs, got;
for (let ceil = -1.6, pass = 0; pass < 5; pass++) {
  const lim = `aresample=192000,alimiter=limit=${(10 ** (ceil / 20)).toFixed(4)}:attack=2:release=60:level=false,aresample=48000`;
  sh('ffmpeg', ['-v', 'error', '-y', '-i', picture, '-i', mix, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', `volume=${gain.toFixed(2)}dB,${lim}`, '-c:a', 'aac', '-b:a', '320k', '-movflags', '+faststart', out]);
  got = measure(out);
  if (got.tp > -1.0) { ceil -= 0.5; continue; }
  if (Math.abs(-14.0 - got.lufs) <= 0.15) break;
  gain += -14.0 - got.lufs;
}
console.log(`[mix] ${out}: ${got.lufs.toFixed(2)} LUFS, ${got.tp.toFixed(2)} dBTP, ${(plan.events ?? []).length} cues`);
