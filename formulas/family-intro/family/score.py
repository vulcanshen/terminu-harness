# The terminu family score: vibraphone and upright bass in G major, with a little jazz harmony, on GarageBand's
# instruments. The user picked it on 2026-12-28 from three auditions (it was "C"); it replaces the synth score of
# 2026-12-01 (in git before this change), which the user found mechanical and whose falling end chime sounded like a
# station signing off.
# A long low chord under the narration (String Ensemble on the low note, French Horns above; Gmaj7, Em7, Cmaj7, D, a
# chord every 6 s; cut above 900 Hz, so it stays out of 1-4 kHz), and short phrases where the plan puts accents. Kinds:
# title, chapter, soft, hit, tension, big (a swelling horn chord and a beat of silence before it), end (climbs and
# lands on the home chord).
#
# The sound is exported in GarageBand by a person: no sampled instrument is played outside GarageBand (the user,
# 2026-12-28). So it takes two runs:
#  1. No export yet for this plan: write score.mid into GB/<key>/ (key: the plan's accents), say what to do in
#     GarageBand, stop (exit 1).
#  2. score.wav exported there: cut it up, write <out dir>/bed.wav and accents.wav (48 kHz stereo float).
# In score.mid every part has a stretch of time to itself: the bed's two instruments one after the other, then each
# accent's part on each instrument in a slot of its own, and the horn swell before a big hit in another. So every track
# stays as GarageBand sets it up, and the gains, the pans and the swell's rise are put on here, part by part. An accent
# is cut from its own slots, so it is the same sample for sample whatever the plan's duration (join.py runs this again
# on a longer plan and finds the same export) and the other accents.
# The exports are kept in the harness clone's .local/ (git ignores it), so this runs from the clone only: an installed
# plugin is a copy of the repo, made again at each version, and what is put into its .local/ is lost.
# Steps in GarageBand: rules.md §4. Needs numpy, soundfile and ffmpeg.
# Usage (Vorge's mix.py and join.py): <python with numpy and soundfile> -I score.py <plan.json> <out dir>
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
GB = REPO / ".local/family-intro-sound/garageband"
SR = 48000
TPS = 1920  # MIDI ticks a second: 960 a beat at 120 bpm
# score.mid's tracks, named after the GarageBand instrument each one is given
TRACK = {"strings": "String Ensemble", "horns": "French Horns", "vibes": "Vibraphone", "upright": "Upright Studio Bass",
         "kit": "Orchestral Kit"}
STEP = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
SLOT, AT, AFTER, GAP = 12.0, 2.0, 6.0, 4.0  # an accent's slot; the accent's place in it; kept after it; between parts
LONGER = 3.0  # a plan this much longer than the export's still finds it (join.py's ring-out: 2.5 s)


def m(s):
    """'F#3' -> 54"""
    return 12 * (int(s[-1]) + 1) + STEP[s[0]] + s.count("#") - s.count("b")


def ms(text):
    return [m(x) for x in text.split()]


def db(x):
    return 10 ** (x / 20)


# the bed: the low note on the strings, the rest on the horns; the first chord is home
CHORDS = [ms("G1 D3 F#3 B3"), ms("E2 D3 G3 B3"), ms("C2 E3 G3 B3"), ms("D2 D3 F#3 A3")]
BED = {"strings": -3, "horns": -4}  # gain dB
BED_VEL = 58
# the accents: per instrument gain dB and pan; "swell" is the horns' rise before a big hit
PART = {"vibes": (-1, 0.1), "upright": (-3, 0), "horns": (-5, 0), "kit": (-6, 0), "swell": (0, 0)}
# each kind as loud as the synth score's (RMS over 1.2 s from 0.1 s before it), measured on GarageBand exports: end on
# the outro's (2026-12-28), the others on gittu's film (2026-12-29)
GAIN = {"title": -5.3, "chapter": -5.7, "soft": -14.3, "hit": -9.4, "tension": -2.5, "big": -4.3, "end": -10.9}


def accent(k, t, add):
    if k == "title":
        add("upright", t, 1.8, m("G1"), 96)
        for n in ms("G3 B3 D4 F#4"):
            add("vibes", t, 1.8, n, 80)
        for j, n in enumerate(ms("D5 G5 B5")):
            add("vibes", t + 0.35 + 0.18 * j, 1.2, n, 74 + 3 * j)
    elif k == "chapter":
        add("vibes", t, 0.5, m("D5"), 78)
        add("vibes", t + 0.15, 0.6, m("G5"), 76)
    elif k == "soft":
        add("vibes", t, 0.35, m("B4"), 70)
    elif k == "hit":
        add("upright", t, 0.6, m("G1"), 110)
        for n in ms("G3 B3 D4 G4"):
            add("vibes", t, 0.5, n, 100)
        for n in ms("D3 G3 B3"):
            add("horns", t, 0.4, n, 96)
    elif k == "tension":
        add("upright", t, 1.0, m("E1"), 104)
        for n in ms("E3 F#3 G3 B3"):
            add("vibes", t, 0.9, n, 84)
    elif k == "big":
        for n in ms("D2 D3 A3 D4"):
            add("swell", t - 1.95, 1.6, n, 100)
        add("upright", t, 2.0, m("G1"), 112)
        for n in ms("G3 B3 D4 F#4 A4"):
            add("vibes", t, 1.3, n, 104)
        for n in ms("G2 D3 G3 B3"):
            add("horns", t, 1.3, n, 100)
        add("kit", t, 2.0, 36, 85)
    elif k == "end":
        for j, n in enumerate(ms("D4 G4 B4 D5")):
            add("vibes", t + 0.12 * j, 0.9, n, 72 + 4 * j)
        land = t + 0.55
        add("upright", land, 2.0, m("G1"), 96)
        for j, n in enumerate(ms("G3 B3 D4 F#4 A4 G5")):
            add("vibes", land + 0.02 * j, 2.3, n, 86)
        for n in ms("D3 G3 B3"):
            add("horns", land, 2.3, n, 74)
    else:
        sys.exit(f"unknown accent kind {k}")


def pre(kind):
    return 2.0 if kind == "big" else 0.1


def layout(sfx, total):
    """Where everything is in score.mid. -> notes {track: [(at, length, note, velocity)]} in score.mid's time;
    bed [(part, start, length)]; accents [[(part, start, length)] per accent]; the end of the last part."""
    notes = {k: [] for k in TRACK}
    # ---- the bed: a chord every 6 s; the home chord from a big hit and from the end
    marks = sorted(e["at"] for e in sfx if e["kind"] in ("big", "end"))
    chords, t0, i = [], 0.0, 0
    while t0 < total:
        t1 = min(total, t0 + 6.0)
        nxt = [x for x in marks if t0 < x < t1]
        if nxt:
            t1 = nxt[0]
        ch = CHORDS[0] if any(abs(t0 - x) < 0.01 for x in marks) else CHORDS[i % len(CHORDS)]
        chords.append((t0, t1, ch))
        t0, i = t1, i + 1
    # common notes held over; each note let go 0.3 s into the next chord (the strings' own release overlaps)
    held, bed_notes = {}, []
    for t0, t1, ch in chords:
        for n in list(held):
            if n not in ch:
                s, _ = held.pop(n)
                bed_notes.append((s, t0 + 0.3 - s, n))
        for n in ch:
            held[n] = (held[n][0], t1) if n in held else (t0, t1)
    for n, (s, e) in held.items():
        bed_notes.append((s, e - s, n))
    brng = np.random.default_rng(1228)
    length = total + AFTER
    bed, start = [], 0.0
    for part in ("strings", "horns"):
        for s, d, n in [x for x in bed_notes if (x[2] < 48) == (part == "strings")]:
            notes[part].append((start + s, d, n, int(BED_VEL + brng.integers(-3, 4))))
        bed.append((part, start, length))
        start += length + GAP
    # ---- the accents: each one's notes as the plan places it, then each part moved into a slot of its own
    accents = []
    for e in sfx:
        kind, at = e["kind"], e["at"]
        rng = np.random.default_rng([20261228, int(round(at * 1000))])
        parts = {}

        def add(part, t, length, note, vel):
            jitter = 0.0 if part == "swell" else float(rng.uniform(-0.008, 0.008))
            v = int(np.clip(vel + rng.integers(-4, 5), 1, 127))
            parts.setdefault(part, []).append((max(0.0, t + jitter - (at - pre(kind))), length, note, v))

        accent(kind, at, add)
        cuts = []
        for part, ns in sorted(parts.items()):
            cut = start + AT - pre(kind)  # the slot's accent at start + AT
            notes["horns" if part == "swell" else part] += [(cut + t, d, n, v) for t, d, n, v in ns]
            cuts.append((part, cut, pre(kind) + AFTER))
            start += SLOT
        accents.append(cuts)
    # a quiet note after everything, so that GarageBand's export goes on past the last part
    notes["kit"].append((start + GAP, 0.05, 36, 1))
    return notes, bed, accents, start


def vlq(n):
    b = [n & 0x7F]
    n >>= 7
    while n:
        b.append(0x80 | (n & 0x7F))
        n >>= 7
    return bytes(reversed(b))


def midi(notes):
    """A standard MIDI file (type 1, 120 bpm, 960 ticks a beat): a tempo track, then one track per instrument."""
    def chunk(kind, data):
        return kind + len(data).to_bytes(4, "big") + data

    def track(events):
        out, last = bytearray(), 0
        for tick, _, ev in sorted(events, key=lambda e: (e[0], e[1])):
            out += vlq(tick - last) + ev
            last = tick
        return chunk(b"MTrk", bytes(out + vlq(0) + b"\xff\x2f\x00"))

    tracks = [track([(0, 0, b"\xff\x51\x03\x07\xa1\x20"), (0, 0, b"\xff\x58\x04\x04\x02\x18\x08")])]
    for ch, (k, name) in enumerate(TRACK.items()):
        nm = name.encode()
        ev = [(0, 0, b"\xff\x03" + vlq(len(nm)) + nm)]
        for t, d, n, v in notes[k]:
            ev.append((round(t * TPS), 2, bytes([0x90 | ch, n, v])))
            ev.append((round((t + d) * TPS), 1, bytes([0x80 | ch, n, 0])))  # a note's end before a note's start
        tracks.append(track(ev))
    head = chunk(b"MThd", (1).to_bytes(2, "big") + len(tracks).to_bytes(2, "big") + (960).to_bytes(2, "big"))
    return head + b"".join(tracks)


def steps(d):
    return (f"The score is exported in GarageBand (rules.md, section 4). Open {d / 'score.mid'} in GarageBand; give "
            f"each track the instrument it is named after ({', '.join(TRACK.values())}) and change nothing else; "
            f"turn the cycle and the metronome off; Share, Export Song to Disk (a person presses it): WAVE, 24-bit, "
            f"named score, into {d}; close the project without saving. Then run this again.")


def read(path, af=None):
    args = ["ffmpeg", "-v", "error", "-i", str(path)] + (["-af", af] if af else [])
    raw = subprocess.run(args + ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def cut(x, start, length):
    i, n = int(round(start * SR)), int(round(length * SR))
    out = np.zeros((n, 2))
    part = x[i:i + n]
    out[:len(part)] = part
    return out


def fit(x, n):
    out = np.zeros((n, 2))
    out[: min(n, len(x))] = x[:n]
    return out


def main():
    if not (REPO / ".git").exists():
        sys.exit(f"{HERE / 'score.py'} is not in a clone of terminu-harness: run the one in the clone (rules.md, section 3)")
    plan = json.loads(Path(sys.argv[1]).read_text())
    out_dir = Path(sys.argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)
    total, sfx = plan["duration"], plan["sfx"]
    key = hashlib.sha1(json.dumps([[e["kind"], round(e["at"], 3)] for e in sfx]).encode()).hexdigest()[:12]
    d = GB / key
    if not (d / "sheet.json").exists():
        d.mkdir(parents=True, exist_ok=True)
        (d / "score.mid").write_bytes(midi(layout(sfx, total)[0]))
        (d / "sheet.json").write_text(json.dumps({"duration": total, "sfx": [[e["kind"], e["at"]] for e in sfx]}, indent=1))
        sys.exit(steps(d))
    made = json.loads((d / "sheet.json").read_text())["duration"]
    if not made - 1e-6 <= total <= made + LONGER:
        sys.exit(f"{d} was written for a {made:.3f} s film and this plan is {total:.3f} s: delete {d} and run this again")
    notes, bed_cuts, acc_cuts, end = layout(sfx, made)
    if midi(notes) != (d / "score.mid").read_bytes():
        sys.exit(f"the notes are not those of {d / 'score.mid'} (score.py changed?): delete {d} and run this again")
    wav = d / "score.wav"
    if not wav.exists() or wav.stat().st_mtime < (d / "score.mid").stat().st_mtime:
        sys.exit(steps(d))
    raw = read(wav)
    if len(raw) < end * SR:
        sys.exit(f"{wav} is {len(raw) / SR:.1f} s, not past its last part at {end:.1f} s: turn the cycle off and export "
                 "the whole song")
    # score.mid has nothing between the bed's strings (out by `made`, rung out in 5 s) and its horns (from made + 10 s)
    gap = cut(raw, made + 5.0, 4.5)
    if np.sqrt(np.mean(gap ** 2)) > db(-60):
        sys.exit(f"{wav} has sound where score.mid has none ({made + 5:.1f} to {made + 9.5:.1f} s): turn the metronome "
                 "off and export again")
    N = int(total * SR)

    # ---- the accents: each one put together from its slots, at its kind's fixed gain
    hushes = [e["at"] for e in sfx if e["kind"] == "big"]
    acc = np.zeros((max(N, int((max([e["at"] for e in sfx], default=0.0) + 8.0) * SR)), 2))
    for e, cuts in zip(sfx, acc_cuts):
        kind, at = e["kind"], e["at"]
        x = np.zeros((int(round((pre(kind) + AFTER) * SR)), 2))
        for part, start, length in cuts:
            y = cut(raw, start, length) * db(PART[part][0])
            pan = PART[part][1]
            y[:, 0 if pan > 0 else 1] *= 1 - abs(pan)
            if part == "swell":
                # the horn chord rises from -40 dB, steeper and steeper, and stops 0.35 s before the hit
                env = np.zeros(len(y))
                i0, i1 = int((pre(kind) - 1.95) * SR), int((pre(kind) - 0.35) * SR)
                env[i0:i1] = db(-40 + 36 * np.linspace(0, 1, i1 - i0) ** 2.2)
                k = int(0.03 * SR)
                env[i1 - k:i1] *= np.linspace(1, 0, k)
                y *= env[:, None]
            x += y
        x *= db(GAIN[kind])
        i = int(round((at - pre(kind)) * SR))
        if i < 0:
            x, i = x[-i:], 0
        n = min(len(x), len(acc) - i)
        acc[i:i + n] += x[:n]
    if np.max(np.abs(acc)) > db(-1):
        print(f"warning: the accents peak at {20 * np.log10(np.max(np.abs(acc))):.1f} dBFS")

    # ---- the bed: its two parts together, cut above 900 Hz; in over 1.5 s, out over the last 3 s, hushed before a big hit
    low = read(wav, af="highpass=f=40,lowpass=f=900,lowpass=f=900")
    bed = fit(sum(cut(low, start, length) * db(BED[part]) for part, start, length in bed_cuts), N)
    tt = np.arange(N) / SR
    penv = np.clip(tt / 1.5, 0, 1) * np.clip((total - tt) / 3.0, 0, 1)
    hush = np.ones(N)
    for h in hushes:
        hush[(tt >= h - 0.35) & (tt < h)] = db(-24)
    ramp = int(0.015 * SR)
    hush = np.convolve(hush, np.ones(ramp) / ramp, mode="same")
    bed *= (penv * hush)[:, None]
    bed *= db(-6) / np.max(np.abs(bed))

    sf.write(out_dir / "bed.wav", bed.astype(np.float32), SR, subtype="FLOAT")
    sf.write(out_dir / "accents.wav", fit(acc, N).astype(np.float32), SR, subtype="FLOAT")
    print(f"score: {total:.1f}s, {len(sfx)} accents, from {wav}")


if __name__ == "__main__":
    main()
