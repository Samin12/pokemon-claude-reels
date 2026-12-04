import fs from 'node:fs';
import path from 'node:path';
import { execFileSync, spawnSync } from 'node:child_process';

const W = '/Users/saminyasar/SaminOS/Projects/chase-reel-skill/from-skool/claude-edit/work/overflow-sky';
const ENGINE = '/Users/saminyasar/SaminOS/Projects/reel-engine';
const SFX = path.join(ENGINE, 'sfx');
const V11_SFX = path.join(ENGINE, 'work/overflow-v11/sfx');
const MEME_SND = path.join(ENGINE, 'library/memes/sound');
const MUSIC = path.join(W, 'backing_yt.mp3'); // Nostalgic Pokemon Music Gen 3 (Hoenn)

const VOICE_IN = path.join(W, 'voice_stable.wav');
const VIDEO_RAW = path.join(W, 'v2/sky_dynamic/renders/overflow-sky-dynamic_boxed.mp4'); // finish_box.mjs output
const MIX_WAV = path.join(W, 'dynamic_mix.wav');
const OUT_MP4 = path.join(W, 'v2/sky_dynamic/renders/overflow-sky-dynamic.mp4');
const FINAL_COPY = '/Users/saminyasar/SaminOS/Projects/chase-reel-skill/overflow-sky-dynamic.mp4';

const DUR = 43.6;

function ffStderr(args) {
  const r = spawnSync('ffmpeg', args, { encoding: 'utf8' });
  return (r.stderr || '') + (r.stdout || '');
}

function sh(cmd, args) {
  return execFileSync(cmd, args, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
}

function measure(file) {
  const err = ffStderr(['-hide_banner', '-i', file, '-af', 'ebur128=peak=true', '-f', 'null', '-']);
  const iMatch = [...err.matchAll(/I:\s+(-?[\d.]+)\s+LUFS/g)].at(-1);
  const tpMatch = [...err.matchAll(/Peak:\s+(-?[\d.]+)\s+dBFS/g)].at(-1);
  return {
    lufs: iMatch ? parseFloat(iMatch[1]) : NaN,
    tp: tpMatch ? parseFloat(tpMatch[1]) : NaN,
  };
}

// 1. Voice leveled to -14.2 LUFS with Hyperedit highshelf filter
const voicePrep = path.join(W, '_voice_dyn.wav');
sh('ffmpeg', ['-v', 'error', '-y', '-i', VOICE_IN, '-t', String(DUR), '-af', 'highshelf=f=6000:g=-4', '-ar', '48000', '-ac', '2', voicePrep]);
const vMeas = measure(voicePrep);
const vGainDb = -14.2 - vMeas.lufs;
console.log(`[voice] raw ${vMeas.lufs.toFixed(2)} LUFS -> gain ${vGainDb >= 0 ? '+' : ''}${vGainDb.toFixed(2)} dB`);

// 2. YouTube Hoenn Pokemon Soundtrack (backing_yt.mp3):
//    At t=3.20s the full theme enters; startFrom = 2.56s lands the entry right on "Claude Code" (0.64s)!
//    Measure this exact 43.6s slice and level it cleanly to -29.0 LUFS (14.8 dB under speech -> warm, nostalgic, audible on phone!).
const START_FROM = 2.56;
const musicRaw = path.join(W, '_music_yt_raw.wav');
sh('ffmpeg', ['-v', 'error', '-y', '-ss', String(START_FROM), '-t', String(DUR), '-i', MUSIC, '-ar', '48000', '-ac', '2', musicRaw]);
const mMeas = measure(musicRaw);
const mTargetLufs = -28.8;
const mGainDb = mTargetLufs - mMeas.lufs;
const mLinear = 10 ** (mGainDb / 20);
console.log(`[music] YT Hoenn raw ${mMeas.lufs.toFixed(2)} LUFS -> gain ${mGainDb >= 0 ? '+' : ''}${mGainDb.toFixed(2)} dB (target ${mTargetLufs} LUFS)`);

const musicPrep = path.join(W, '_music_dyn.wav');
// The music plays straight through [Samin, 2026-12-04: it cut out on "instead of hitting your Claude limit"].
// Only the half-second breath before "ceiling" stays, so the vine boom lands.
const volExpr = [
  `if(between(t,37.82,38.30),0,`,
  `${mLinear.toFixed(4)})`,
].join('');
sh('ffmpeg', [
  '-v', 'error', '-y', '-i', musicRaw,
  '-af', `bass=g=2:f=110,volume='${volExpr}':eval=frame,afade=t=in:st=0:d=0.08,afade=t=out:st=${(DUR - 0.65).toFixed(2)}:d=0.65`,
  '-ar', '48000', '-ac', '2', musicPrep,
]);

// 3. Full Hyperedit SFX + 6 Meme audio events (dramatic profile, ZERO pings!)
const sfxFile = (name) => {
  const p1 = path.join(SFX, `${name}.mp3`);
  if (fs.existsSync(p1)) return p1;
  const p2 = path.join(V11_SFX, `${name}.mp3`);
  if (fs.existsSync(p2)) return p2;
  throw new Error(`Missing SFX: ${name}`);
};

const EVENTS = [
  { at: 0.00,  file: sfxFile('lib_whip'),         vol: 0.28 },
  { at: 0.64,  file: sfxFile('lib_bass_drop'),    vol: 0.72 },
  { at: 2.14,  file: sfxFile('lib_punch_hit'),    vol: 0.36 },
  { at: 2.93,  file: sfxFile('lib_whoosh_fast'),  vol: 0.26 },
  { at: 3.66,  file: sfxFile('lib_whoosh_soft'),  vol: 0.25 },
  { at: 5.74,  file: sfxFile('lib_punch_hit'),    vol: 0.40 },
  { at: 7.48,  file: path.join(MEME_SND, 'anime_wow.mp3'), vol: 0.16, dur: 1.45 },
  { at: 8.94,  file: sfxFile('lib_whoosh_fast'),  vol: 0.26 },
  { at: 9.54,  file: sfxFile('lib_pop_2'),        vol: 0.26 },
  { at: 13.04, file: sfxFile('lib_punch_hit'),    vol: 0.36 },
  { at: 14.10, file: path.join(MEME_SND, 'mind_blown.mp3'), vol: 0.16, ss: 0.6, dur: 1.55 },
  { at: 15.80, file: sfxFile('lib_whoosh_fast'),  vol: 0.24 },
  { at: 15.94, file: sfxFile('lib_pop'),          vol: 0.21 },
  { at: 16.74, file: sfxFile('lib_pop'),          vol: 0.21 },
  { at: 17.58, file: sfxFile('lib_pop'),          vol: 0.21 },
  { at: 18.62, file: sfxFile('lib_pop'),          vol: 0.21 },
  { at: 19.22, file: sfxFile('lib_pop'),          vol: 0.21 },
  { at: 19.56, file: sfxFile('lib_pop'),          vol: 0.21 },
  { at: 20.18, file: sfxFile('lib_pop'),          vol: 0.21 },
  { at: 20.60, file: path.join(MEME_SND, 'dj_khaled_another_one.mp3'), vol: 0.16, ss: 0.1, dur: 1.05 },
  { at: 21.59, file: sfxFile('lib_whoosh_soft'),  vol: 0.24 },
  { at: 22.34, file: sfxFile('lib_glitch'),       vol: 0.32 },
  { at: 23.25, file: path.join(MEME_SND, 'windows_xp_error.mp3'), vol: 0.20, dur: 1.50 },
  { at: 24.78, file: sfxFile('lib_whoosh_fast'),  vol: 0.26 },
  { at: 26.70, file: sfxFile('lib_whoosh_fast'),  vol: 0.28 },
  { at: 28.20, file: sfxFile('lib_pop_2'),        vol: 0.26 },
  { at: 30.71, file: sfxFile('lib_whoosh_fast'),  vol: 0.25 },
  { at: 31.05, file: sfxFile('lib_pop_2'),        vol: 0.24 },
  { at: 31.98, file: sfxFile('lib_page_swipe'),   vol: 0.26 },
  { at: 33.02, file: sfxFile('lib_pop_2'),        vol: 0.26 },
  { at: 35.71, file: sfxFile('lib_whoosh_fast'),  vol: 0.26 },
  { at: 38.30, file: sfxFile('lib_vine_boom'),    vol: 0.28 },
  { at: 38.30, file: sfxFile('lib_punch_hit'),    vol: 0.36 },
  { at: 39.22, file: sfxFile('lib_whoosh_soft'),  vol: 0.25 },
  { at: 39.65, file: path.join(MEME_SND, 'its_free_real_estate.mp3'), vol: 0.18, ss: 0.35, dur: 1.65 },
  { at: 41.35, file: sfxFile('lib_whoosh_soft'),  vol: 0.24 },
  { at: 41.44, file: sfxFile('lib_pop'),          vol: 0.28 },
  { at: 42.30, file: sfxFile('lib_notification'), vol: 0.28 },
];

const inputs = ['-i', voicePrep, '-i', musicPrep];
const filters = [
  `[0:a]volume=${vGainDb.toFixed(2)}dB,apad=whole_dur=${DUR}[v0]`,
  `[1:a]apad=whole_dur=${DUR}[m0]`,
];
const mixLabels = ['[v0]', '[m0]'];

EVENTS.forEach((ev, idx) => {
  if (ev.ss) inputs.push('-ss', String(ev.ss));
  if (ev.dur) inputs.push('-t', String(ev.dur));
  inputs.push('-i', ev.file);
  const inIdx = idx + 2;
  const delayMs = Math.max(0, Math.round(ev.at * 1000));
  const fadeOut = ev.dur ? `,afade=t=out:st=${Math.max(0, ev.dur - 0.08).toFixed(2)}:d=0.08` : '';
  filters.push(`[${inIdx}:a]aresample=48000,aformat=channel_layouts=stereo,volume=${ev.vol}${fadeOut},adelay=${delayMs}|${delayMs}[e${idx}]`);
  mixLabels.push(`[e${idx}]`);
});

filters.push(`${mixLabels.join('')}amix=inputs=${mixLabels.length}:duration=first:dropout_transition=0:normalize=0,atrim=0:${DUR}[out]`);
console.log(`[mix] mixing voice + Hoenn Pokemon soundtrack + ${EVENTS.length} Hyperedit SFX/meme tracks...`);
sh('ffmpeg', ['-v', 'error', '-y', ...inputs, '-filter_complex', filters.join(';'), '-map', '[out]', '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s24le', MIX_WAV]);

if (!fs.existsSync(VIDEO_RAW)) {
  console.log(`[mix] ${MIX_WAV} ready (waiting for ${VIDEO_RAW})`);
  process.exit(0);
}

let got = { lufs: NaN, tp: NaN };
let gain = -14.0 - measure(MIX_WAV).lufs;
for (let ceil = -1.6, pass = 0; pass < 5; pass++) {
  const lim = `aresample=192000,alimiter=limit=${(10 ** (ceil / 20)).toFixed(4)}:attack=2:release=60:level=false,aresample=48000`;
  sh('ffmpeg', [
    '-v', 'error', '-y',
    '-i', VIDEO_RAW, '-i', MIX_WAV,
    '-map', '0:v', '-map', '1:a',
    '-c:v', 'copy',
    '-af', `volume=${gain.toFixed(2)}dB,${lim}`,
    '-c:a', 'aac', '-b:a', '320k', '-movflags', '+faststart',
    OUT_MP4,
  ]);
  got = measure(OUT_MP4);
  console.log(`[master pass ${pass + 1}] gain=${gain.toFixed(2)}dB ceil=${ceil}dB -> ${got.lufs.toFixed(2)} LUFS, ${got.tp.toFixed(2)} dBTP`);
  if (got.tp > -1.0) { ceil -= 0.5; continue; }
  const off = -14.0 - got.lufs;
  if (Math.abs(off) <= 0.15) break;
  gain += off;
}

fs.copyFileSync(OUT_MP4, FINAL_COPY);
console.log(`[done] saved ${FINAL_COPY} (${got.lufs.toFixed(2)} LUFS / ${got.tp.toFixed(2)} dBTP)`);
