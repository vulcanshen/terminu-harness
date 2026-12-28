"""The ending's sound, the same for every member: its narration (tts/final/takes) at the times of timeline.json and the
family score (../family/score.py) under it. Moved here from the gittu film's folder (its tools/sound.py, 2026-12-10)
when the ending's sound left git (the user, 2026-12-28: a file of GarageBand's sounds that people can put after their
videos is close to what GarageBand's licence does not allow); the mix is unchanged.

The music: QUIET dB under the film's (the pad at -30-QUIET LUFS before it is ducked, the film's at -30; the end accent
QUIET dB under the film's own, which is at the same fixed gain). No rise and fall like the film's, so one accent only:
the end, 0.15 s after the last line, on the playlist card, where the film puts its own. No chapter accent on the
chapter card: the film's own end accent is still sounding when the ending starts. The pad comes in over 1.5 s and goes
out over the last 3 s (score.py), and the whole fades out with the picture (FADE_OUT).
Mixed as Vorge's mix.py: each line at -17 LUFS, the pad ducked under the narration, the accent not; the whole at -16 LUFS,
peaks under -1 dBFS (a fixed gain from a measurement, then the limiter).

Writes into this repo's .local/family-intro-sound/ (git ignores it): SOUND, what every member's ending is put with
(handoff.json spec.segments.outro_sound), and outro-work/ (the music alone, the narration, the mix). score.py stops the
first time and says what to export in GarageBand; run this again after.
    <python with numpy and soundfile> -I sound.py
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[2] / ".local/family-intro-sound"
SOUND = OUT / "terminu-outro-sound-2026-12-28.wav"  # a new date in the name whenever the sound changes (rules.md 5)
W = OUT / "outro-work"
QUIET, FADE_OUT, LIMIT = 4.0, 0.8, 0.89
tl = json.loads((HERE / "timeline.json").read_text())
D = tl["length"]


def run(args):
    r = subprocess.run([str(a) for a in args], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"failed: {' '.join(map(str, args[:6]))}...\n{r.stderr[-2000:]}")
    return r


def loudness(path):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"])
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", r.stderr)[-1])


def main():
    W.mkdir(parents=True, exist_ok=True)
    end_at = round(tl["lines"][-1]["end"] + 0.15, 3)
    (W / "plan.json").write_text(json.dumps({"duration": D, "sfx": [{"kind": "end", "at": end_at, "cue": tl["lines"][-1]["id"]}]}, indent=1))
    r = subprocess.run([sys.executable, "-I", HERE.parent / "family/score.py", W / "plan.json", W], capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr.strip())
    bed, acc = W / "bed.wav", W / "accents.wav"
    ag = -QUIET  # score.py's end accent is at the same fixed gain in the film and here
    bi, _ = loudness(bed)
    bg = -30 - QUIET - bi
    # the narration: each line measured, then a fixed gain to -17 LUFS (mix.py)
    inputs, filters, labels = ["-f", "lavfi", "-t", f"{D:.3f}", "-i", "anullsrc=r=48000:cl=mono"], [], ["[0:a]"]
    for k, ln in enumerate(tl["lines"], start=1):
        f = HERE / f"tts/final/takes/{ln['id']}-1.wav"
        i, _ = loudness(f)
        ms = int(round(ln["speech"] * 1000))
        inputs += ["-i", f]
        filters.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=mono,volume={-17 - i:.2f}dB,adelay={ms}|{ms}[a{k}]")
        labels.append(f"[a{k}]")
    filters.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0:dropout_transition=0,apad=whole_dur={D:.3f},atrim=0:{D:.3f}[v]")
    (W / "voice-filter.txt").write_text(";\n".join(filters))
    voice, music, mixed = W / "voice.wav", W / "music.wav", W / "mix.wav"
    run(["ffmpeg", "-y", "-v", "error", *inputs, "-/filter_complex", W / "voice-filter.txt", "-map", "[v]", "-ar", "48000", voice])
    fade = f"afade=t=out:st={D - FADE_OUT:.3f}:d={FADE_OUT}"
    # the music alone: the pad ducked under the narration (mix.py's sidechain), the accent not
    run(["ffmpeg", "-y", "-v", "error", "-i", voice, "-i", bed, "-i", acc, "-filter_complex",
         "[0:a]pan=stereo|c0=c0|c1=c0[v];"
         f"[1:a]volume={bg:.2f}dB[b];[b][v]sidechaincompress=threshold=0.05:ratio=6:attack=30:release=600[bd];"
         f"[2:a]volume={ag:.2f}dB[ac];[bd][ac]amix=inputs=2:normalize=0,atrim=0:{D:.3f},{fade}[m]",
         "-map", "[m]", "-ar", "48000", music])
    # the whole: narration and music, the limiter; one fixed gain to -16 LUFS and the limiter again
    run(["ffmpeg", "-y", "-v", "error", "-i", voice, "-i", music, "-filter_complex",
         f"[0:a]pan=stereo|c0=c0|c1=c0[v];[v][1:a]amix=inputs=2:normalize=0,atrim=0:{D:.3f},alimiter=limit={LIMIT}:level=false[m]",
         "-map", "[m]", "-ar", "48000", mixed])
    i, _ = loudness(mixed)
    run(["ffmpeg", "-y", "-v", "error", "-i", mixed, "-af", f"volume={-16 - i:.2f}dB,alimiter=limit={LIMIT}:level=false", SOUND])
    # the report: loudness, peaks, how the music comes in and goes out (50 ms frames, the louder channel)
    mi, mp = loudness(music)
    si, sp = loudness(SOUND)
    a, sr = sf.read(music, always_2d=True)
    h = sr // 20
    lev = 20 * np.log10(np.sqrt(np.mean(a[: len(a) // h * h].reshape(-1, h, 2) ** 2, axis=(1, 2))) + 1e-9)
    up = next(j for j, v in enumerate(lev) if v > lev.max() - 12) / 20
    quiet = next(j for j, v in enumerate(reversed(lev)) if v > -60) / 20
    print(f"the music: {mi:.1f} LUFS, true peak {mp:.1f} dBTP (the pad {bg:+.1f} dB to {-30 - QUIET:.0f} LUFS before ducking, "
          f"the end accent {ag:+.1f} dB)")
    print(f"  within 12 dB of its loudest at {up:.2f} s; the end accent at {end_at:.2f} s (the last line ends "
          f"{tl['lines'][-1]['end']:.2f}); under -60 dBFS for the last {quiet:.2f} s of {D:.2f}")
    print(f"{SOUND}: {si:.1f} LUFS, true peak {sp:.1f} dBTP (mix {i:.1f} LUFS, gain {-16 - i:+.2f} dB)")


if __name__ == "__main__":
    main()
