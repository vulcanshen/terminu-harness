#!/bin/sh
# The terminu family's narrator (handoff.json spec.narrate), as Vorge calls it:
#   sh narrate.sh <tts dir> [ids...]      (with ids, only those lines are made again; the others are kept)
# Reads <tts dir>/narration.json, writes <tts dir>/final/takes/<id>-1.wav and final/words.json (narrate/narrate.py:
# Kokoro af_heart 1.0, with VORGE_TTS_PY, the python that has kokoro). Offline: the voice model is already downloaded.
# The FutureWarning lines the libraries print are left out; narrate.py's own exit status is kept.
D="$(cd "$(dirname "$0")" && pwd)"
: "${VORGE_TTS_PY:?VORGE_TTS_PY is not set (the python that has kokoro)}"
exec 4>&1
status=$( { { HF_HUB_OFFLINE=1 "$VORGE_TTS_PY" -I "$D/narrate/narrate.py" "$@" 2>&1; echo $? >&3; } \
  | grep -v -e FutureWarning -e warnings.warn >&4; } 3>&1 )
exec 4>&-
exit "$status"
