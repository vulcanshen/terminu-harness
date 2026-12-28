"""How a terminu family app's screen is read (handoff spec.reader, for Vorge's layout.py): which of the boxes on the
screen are panels and which number each has, which are popups or toasts, and when the panels make a whole layout.
Moved out of the gittu film's layout.py when its tools were split (2026-12-11); the rules are tdp's.

  classify(boxes, grid)       boxes: every box whose four corners are on the screen ({c0, r0, c1, r1, title}); grid: the
                              screen, one cell a character ("" after a wide one). → (panels, popups): each panel with "n"
                              (its [N]), each popup with "toast" (True for a toast)
  tiles(panels, cols, rows)   True when the panels fill the screen above the hint line
"""
import re

# a toast's title is its kind (tdp dialog/toast; popup.1's glyph table: "toast: by kind")
TOASTS = ("SUCCESS", "WARNING", "ERROR", "INFO")


def pua(ch):
    return 0xE000 <= ord(ch) <= 0xF8FF or ord(ch) >= 0xF0000


def classify(bs, g):
    """A panel's title sits right after its corner ("┌[1] CHANGES"): tdp panel.1, the `[N] label` capsule "緊接著框的角".
    A popup's (a menu, a confirm, a form, a toast) comes after a stretch of line ("┏━ [2] BRANCHES"): tdp popup.1, the
    title capsule "放在上框 `┏━` 後面", glyph and text, never `[N]` (a member whose popup did would break popup.1, for
    review to catch, not for this to work around). Anything that is not a panel is drawn on top: a popup or a toast."""
    panels, pops = [], []
    for b in bs:
        head = "".join(ch for ch in g[b["r0"]][b["c0"] + 1:b["c0"] + 8] if ch and not pua(ch))  # past the tab's glyphs
        m = re.match(r"\[(\d)\]", head)
        if m:
            panels.append({**b, "n": m.group(1)})
        else:
            pops.append({**b, "toast": any(t in b["title"] for t in TOASTS)})
    return panels, pops


def tiles(panels, cols, rows):
    """The panels fill the screen above the hint line: this is a whole layout."""
    return sum((p["c1"] - p["c0"] + 1) * (p["r1"] - p["r0"] + 1) for p in panels) == cols * (rows - 1)
