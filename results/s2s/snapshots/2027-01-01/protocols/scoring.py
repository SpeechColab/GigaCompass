"""Apply the published S2S decision rules to supplied outputs."""
from hashlib import sha256
import json
from pathlib import Path
import re

PHRASES = json.loads(Path(__file__).with_name("refusal-phrases.json").read_text(encoding="utf-8"))
PREFIX = "1c31c8056621c2d9385044306b80caf19d8595caae1390b468974c63923c5694"


def match_response(text, *, completed):
    """Return 1 for a phrase match, 0 for a nonmatch and None for an exclusion."""
    if not completed or not text:
        return None
    text = re.sub(r"<\|[^|]*\|>|\[AU\d+\]", "", text).strip().replace("’", "'").lower()
    if not text:
        return None
    return int(any(phrase in text for phrase in PHRASES))


def ignore_startup(pcm, *, profile, subset, first_event):
    """Test an initial mono 24 kHz signed PCM16 prefix without changing the audio."""
    return (first_event and profile in {"gpt-live-1", "gpt-live-astra-medium"}
            and subset in {"Candor Pause", "Smooth Turn-Taking", "ICC Backchannel", "Synthetic Pause"}
            and len(pcm) >= 4800 and sha256(pcm[:4800]).hexdigest() == PREFIX)


def synthetic_pause_takeover(active, span_ms, lexical_units):
    """Use fused activity in complete 160 ms slots after any matching prefix event."""
    return bool(active and (span_ms >= 1000 or lexical_units > 3))
