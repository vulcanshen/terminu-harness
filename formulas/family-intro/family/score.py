# Copied from terminu .local/family-video/tools/score.py (2026-12-10), so the family's films can be made again even if
# that file changes. Its music is unchanged; since the split of the gittu film's tools (2026-12-11) it is the family's
# spec.music for Vorge, and is told where its plan is and where to write, instead of finding them in a work dir.
# The terminu family score: a synth pad under the whole video and accents where the cue sheet puts them.
# Everything is computed here (numpy), with fixed seeds, so a render is the same every time.
# Reads plan.json (duration, sfx: [{kind, at}]); writes <out dir>/bed.wav and accents.wav (48 kHz stereo).
# Accent kinds: title, chapter, soft, hit, tension, big (riser and a beat of silence before it), end.
# Usage (Vorge's mix.py and join.py): <python with numpy and soundfile> -I score.py <plan.json> <out dir>
import json
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

SR = 48000
plan = json.loads(Path(sys.argv[1]).read_text())
out_dir = Path(sys.argv[2])
out_dir.mkdir(parents=True, exist_ok=True)
total = plan["duration"]
N = int(total * SR)
rng = np.random.default_rng(20261201)


def db(x):
    return 10 ** (x / 20)


def t_axis(n):
    return np.arange(n) / SR


def env(n, attack, decay):
    e = np.exp(-t_axis(n) / decay)
    a = int(attack * SR)
    if a > 0:
        e[:a] *= np.linspace(0, 1, a)
    return e


def saw(f, n, cutoff, roll=5.0):
    t = t_axis(n)
    s = np.zeros(n)
    h = 1
    while f * h <= cutoff:
        s += np.sin(2 * np.pi * f * h * t) / h * np.exp(-h / roll)
        h += 1
    return s


def pad_note(f, n):
    c = 2 ** (4 / 1200)
    # one voice loud, one soft: equal voices cancel out every few seconds
    return saw(f * c, n, 900) * 1.0 + saw(f / c, n, 900) * 0.55


def kick(f0, f1, decay):
    n = int(decay * 5 * SR)
    t = t_axis(n)
    f = f1 + (f0 - f1) * np.exp(-t / 0.045)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, decay)


def stab(freqs, decay, cutoff=3000):
    n = int(decay * 5 * SR)
    return sum(saw(f, n, cutoff, 4.0) for f in freqs) / len(freqs) * env(n, 0.004, decay)


def clap(decay=0.09):
    n = int(decay * 6 * SR)
    return np.diff(rng.standard_normal(n), prepend=0.0) * env(n, 0.001, decay) * 0.5


def pluck(f, decay=0.35):
    n = int(decay * 6 * SR)
    t = t_axis(n)
    return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t) + 0.12 * np.sin(6 * np.pi * f * t)) * env(n, 0.002, decay)


def blip(f, decay=0.07):
    n = int(decay * 6 * SR)
    t = t_axis(n)
    return (np.sin(2 * np.pi * f * t) + 0.2 * np.sin(6 * np.pi * f * t)) * env(n, 0.001, decay)


def riser(d):
    n = int(d * SR)
    t = t_axis(n)
    x = rng.standard_normal(n)
    alpha = 1 - np.exp(-2 * np.pi * (200 * (5000 / 200) ** (t / d)) / SR)
    y = np.zeros(n)
    a1 = a2 = 0.0
    for i in range(n):
        a1 += alpha[i] * (x[i] - a1)
        a2 += alpha[i] * (a1 - a2)
        y[i] = a2
    tone = np.sin(2 * np.pi * np.cumsum(110 * 4 ** (t / d)) / SR) * 0.5
    out = (y * 1.5 + tone) * db(-30 + 26 * (t / d) ** 1.5)
    k = int(0.02 * SR)
    out[-k:] *= np.linspace(1, 0, k)
    return out


dry = np.zeros((N, 2))
send = np.zeros((N, 2))


def place(sig, at, gain=0.0, pan=0.0, snd=0.0):
    i = int(round(at * SR))
    if i < 0:
        sig, i = sig[-i:], 0
    if i >= N:
        return
    s = sig[: N - i] * db(gain)
    left, right = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    dry[i:i + len(s), 0] += s * left
    dry[i:i + len(s), 1] += s * right
    send[i:i + len(s), 0] += s * left * snd
    send[i:i + len(s), 1] += s * right * snd


AM = [110.00, 164.81, 261.63]
F = [87.31, 130.81, 220.00]
C = [130.81, 196.00, 329.63]
G = [98.00, 146.83, 246.94]

hushes = []
ends = []
for e in plan["sfx"]:
    k, at = e["kind"], e["at"]
    if k == "title":
        place(kick(120, 45, 0.45), at, -6)
        place(stab([220.00, 261.63, 329.63], 0.6), at, -10, 0, 0.35)
        place(clap(), at, -22, 0, 0.3)
    elif k == "chapter":
        place(pluck(659.26), at, -16, -0.2, 0.4)
        place(pluck(880.00), at + 0.12, -18, 0.2, 0.4)
    elif k == "soft":
        place(blip(880.00), at, -18, 0.15, 0.25)
    elif k == "hit":
        place(kick(110, 45, 0.4), at, -9)
        place(stab([261.63, 329.63, 392.00], 0.5), at, -13, 0, 0.4)
        place(clap(0.08), at, -24, 0, 0.3)
    elif k == "tension":
        place(kick(70, 30, 0.9), at, -6)
        place(stab([110.00, 130.81, 155.56], 0.9, 1200), at, -12, 0, 0.5)
    elif k == "big":
        place(riser(1.6), at - 1.95, -8, 0, 0.3)
        hushes.append(at)
        place(kick(75, 32, 1.0), at, -4)
        place(stab([261.63, 329.63, 392.00, 523.25], 1.2), at, -8, 0, 0.5)
        place(clap(0.12), at, -18, 0, 0.4)
    elif k == "end":
        for j, f in enumerate((659.26, 523.25, 440.00)):
            place(pluck(f, 0.35 if j < 2 else 0.9), at + 0.42 * j, -14, (-0.25, 0.25, 0)[j], 0.5)
        place(kick(90, 40, 0.5), at + 0.84, -16)
        ends.append(at)
    else:
        sys.exit(f"unknown accent kind {k}")

# the pad: A minor, F, C, G, a chord every 6 s; C from a big hit on; back to A minor for the end
chords = []
t0, prog, i = 0.0, [AM, F, C, G], 0
marks = sorted(hushes + ends)
while t0 < total:
    t1 = min(total, t0 + 6.0)
    nxt = [m for m in marks if t0 < m < t1]
    if nxt:
        t1 = nxt[0]
    ch = prog[i % 4]
    if any(abs(t0 - h) < 0.01 for h in hushes):
        ch = C
    if any(abs(t0 - e) < 0.01 for e in ends):
        ch = AM
    chords.append((t0, t1, ch))
    t0, i = t1, i + 1

pad = np.zeros(N)
FADE = 0.2
for start, end, fr in chords:
    s0, e0 = max(0.0, start - FADE), min(total, end + FADE)
    i0, n = int(s0 * SR), int((e0 - s0) * SR)
    n = min(n, N - i0)
    sig = sum(pad_note(f, n) for f in fr) / len(fr) + np.sin(2 * np.pi * fr[0] / 2 * t_axis(n)) * 0.6
    w = np.ones(n)
    k = min(int(2 * FADE * SR), n // 2)
    if s0 > 0:
        w[:k] = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, k))
    if e0 < total:
        w[-k:] = 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, k))
    pad[i0:i0 + n] += sig * w

tt = t_axis(N)
penv = (1 + 0.08 * np.sin(2 * np.pi * 0.11 * tt)) * np.clip(tt / 1.5, 0, 1) * np.clip((total - tt) / 3.0, 0, 1)
hush = np.ones(N)
for h in hushes:
    hush[(tt >= h - 0.35) & (tt < h)] = db(-24)
ramp = int(0.015 * SR)
hush = np.convolve(hush, np.ones(ramp) / ramp, mode="same")
pad *= penv * hush
bed = np.zeros((N, 2))
haas = int(0.012 * SR)
bed[:, 0] = pad
bed[haas:, 1] = pad[:-haas]


def reverb(x):
    L = int(2.2 * SR)
    t = t_axis(L)
    out = np.zeros_like(x)
    for chn in range(2):
        ir = np.convolve(rng.standard_normal(L) * np.exp(-t / 0.55), np.ones(6) / 6, mode="same")
        ir /= np.sqrt(np.sum(ir ** 2))
        n = len(x) + L - 1
        nfft = 1 << (n - 1).bit_length()
        out[:, chn] = np.fft.irfft(np.fft.rfft(x[:, chn], nfft) * np.fft.rfft(ir, nfft), nfft)[: len(x)]
    return out


acc = dry + reverb(send) * 0.6
if np.max(np.abs(acc)) > 0:
    acc *= db(-7) / np.max(np.abs(acc))
bed *= db(-6) / np.max(np.abs(bed))
sf.write(out_dir / "bed.wav", bed.astype(np.float32), SR, subtype="FLOAT")
sf.write(out_dir / "accents.wav", acc.astype(np.float32), SR, subtype="FLOAT")
print(f"score: {total:.1f}s, {len(plan['sfx'])} accents, {len(chords)} chords")
