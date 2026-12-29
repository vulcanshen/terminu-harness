# Narration for the terminu family videos with Kokoro (af_heart, speed 1.0), in the layout makevideo reads:
#   <tts>/final/narration.json, picks.json, takes/<id>-1.wav, and words.json (each word's time, for the SRT files).
# "text" is what is read (Kokoro's [word](/phonemes/) works there), "display" is the subtitle.
# Usage: .local/family-video/tts/.venv/bin/python -I narrate.py <video work dir>/tts [id ...]
#   with ids, only those are made again; the others are kept.
import json
import shutil
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro import KPipeline

VOICE, SPEED, SR = "af_heart", 1.0, 24000
tts = Path(sys.argv[1])
only = set(sys.argv[2:])
spec = json.loads((tts / "narration.json").read_text())
final = tts / "final"
(final / "takes").mkdir(parents=True, exist_ok=True)
words_file = final / "words.json"
words = json.loads(words_file.read_text()) if words_file.exists() else {}

pipe = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M")
for s in spec["scenes"]:
    if only and s["id"] not in only:
        continue
    if not s.get("text"):
        continue
    chunks, ws, off = [], [], 0.0
    for r in pipe(s["text"], voice=VOICE, speed=SPEED):
        a = r.audio.numpy() if hasattr(r.audio, "numpy") else np.asarray(r.audio)
        for tk in r.tokens or []:
            if tk.start_ts is not None:
                ws.append([tk.text, round(off + tk.start_ts, 3), round(off + (tk.end_ts or tk.start_ts), 3)])
        chunks.append(a)
        off += len(a) / SR
    audio = np.concatenate(chunks)
    sf.write(final / "takes" / f"{s['id']}-1.wav", audio, SR, subtype="PCM_16")
    words[s["id"]] = ws
    print(f"{s['id']:6} {len(audio) / SR:5.2f}s  {s['display']}")

shutil.copyfile(tts / "narration.json", final / "narration.json")
(final / "picks.json").write_text(json.dumps({s["id"]: 1 for s in spec["scenes"]}, indent=1))
words_file.write_text(json.dumps(words, indent=1, ensure_ascii=False))
