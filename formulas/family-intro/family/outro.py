"""The terminu family's ending for one member (moved out of the gittu film's post.py when its tools were split,
2026-12-11). It is drawn by Vorge's film page (post.py page_html), so the keycap strip, the cards and the bar look as
in the member's film.

NOT SEPARATED CLEANLY (listed for vorge): importing Vorge's post.py reads a film folder (cfg: film.json, cues), and the
ending's folder has none; run it with VORGE_FILM set to a member's film folder until that is settled. Not run since
the split: the ending's picture was rendered before it, with post.py outro.
"""
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, sys.argv[1])
import post as vp  # noqa: E402  (Vorge's film page)


def main():
    """The terminu family's ending (.vorge/terminu-outro) for one member, drawn by this film's page (vorge 2026-12-10:
    the keycap strip, the cards coming in, the bar and the corner line are what the viewer sees in this film).
        VORGE_FILM=<a film folder> $VORGE_PY -I outro.py <Vorge's tools> <ending dir> <app>
    Reads the ending's shared timeline (shared/timeline.json: its cards, and app: when the member's screen is on), its
    cards (shared/cards/; the chapter card in three layers, chapter-0/1/2) and the member's retimed take with its keys
    (members/<app>/take/take.mp4 and keys.json, tools/take.py). Writes members/<app>/post.json and members/<app>/hf/;
    render it with: cd members/<app>/hf && $VORGE_HYPERFRAMES render -o <picture.mp4>.
    For the ending (2026-12-10), so the family's later films know what is this film's and what is general: cap_label and
    page_html were taken out of cmd_build (it does as before); the page's steps are drawn only when there are steps (the
    ending has none: this film's steps end at its recap, and the ending's bar stays empty). The ending has no camera
    moves, lit parts, boxes, labels or maps. Its cards come in as this film's do: over the take, OVER; after another
    card, a cut; a chapter card's layers 0.25 s apart."""
    d, app = Path(sys.argv[2]).resolve(), sys.argv[3]
    tl = json.loads((d / "shared/timeline.json").read_text())
    m = d / "members" / app
    meas = json.loads((m / "take/keys.json").read_text())
    start, (on, off) = meas["start"], tl["app"]
    caps = [{"t": round(start + k["real"], 3), "text": vp.cap_label(k["key"]), "typed": False} for k in meas["keys"]]
    cards = []
    for c in tl["cards"]:
        cards.append({"kind": "card", "card": c["card"], "chapter": "", "film": c["from"], "dur": round(c["to"] - c["from"], 3),
                      "fin": vp.OVER if abs(c["from"] - off) < 1e-6 else 0.0, "fout": vp.OVER if abs(c["to"] - on) < 1e-6 else 0.0,
                      "layers": [f"chapter-{n}" for n in range(3)] if c["card"] == "chapter" else [c["card"]]})
    D = round(tl["length"], 3)
    post = {"film_end": D, "camera": [], "spots": [], "cardboxes": [], "caps": caps, "cards": cards, "chapters": [],
            "chapter_titles": {}, "conclusions": [], "agendas": [], "steps": None, "minis": [], "grid": {},
            "corner": tl["frame"]["corner"], "typing": 0.05, "installDur": 1.0}
    (m / "post.json").write_text(json.dumps(post, indent=1, ensure_ascii=False))
    hf = m / "hf"
    (hf / "media").mkdir(parents=True, exist_ok=True)
    for old in (hf / "media").glob("*.png"):
        old.unlink()
    shutil.copyfile(m / "take/take.mp4", hf / "media/take.mp4")
    shutil.copyfile(vp.HF_GSAP, hf / "gsap.min.js")
    clips = [f'    <video id="take-1" class="clip take" src="media/take.mp4" muted data-start="{start}" '
             f'data-duration="{round(off + vp.OVER - start, 3)}" data-media-start="0"></video>']
    cardimgs = []
    for n, s in enumerate(cards):
        for j, name in enumerate(s["layers"]):
            shutil.copyfile(d / f"shared/cards/{name}.png", hf / f"media/{name}.png")
            cardimgs.append(f'  <img id="card-{n + 1}-{j}" class="clip card" data-card="{n}" data-layer="{j}" src="media/{name}.png" '
                            f'data-start="{s["film"]}" data-duration="{s["dur"]}">')
    (hf / "index.html").write_text(vp.page_html(post, clips, cardimgs, D))
    print(f"{m / 'post.json'}, {hf / 'index.html'}: {D:.1f} s, {len(caps)} keycaps, {len(cards)} cards, the take {start}–"
          f"{round(off + vp.OVER, 3)} s")


if __name__ == "__main__":
    main()
