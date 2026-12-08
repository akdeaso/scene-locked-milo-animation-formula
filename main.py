"""Scene-Locked: The Milo Animation Formula.

Writes the formula to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt). Gate: UTF-8 text, 1-1000 characters.
"""

import os
import sys

MAX_CHARS = 1000

TEXT = (
    "FORMULA: Milo the Orange Cat and the Rain Lantern.\n"
    "CHARACTER LOCK (paste verbatim into every scene prompt): 'Milo, small orange "
    "tabby, white chest, green eyes, big head, cel-shaded 3D, amber fur, red scarf.' "
    "Same reference image + seed 42.\n"
    "PROMPT TEMPLATE: [CHARACTER LOCK] + [scene action] + [camera: dolly-in] + "
    "[light: cool blue rain, warm lantern glow] + [style: Ghibli-like, 24fps, 16:9].\n"
    "WORKFLOW: 1) storyboard 6 scenes; 2) keyframes Midjourney v6 (--ar 16:9 "
    "--style raw); 3) animate Runway Gen-4 (camera lock, motion 5); 4) Topaz 4K "
    "upscale; 5) CapCut edit, 24fps.\n"
    "SOUND (same mix every scene): rain loop -18dB, lantern hum 220Hz -30dB, piano "
    "motif, no dialogue.\n"
    "SCENES: 1) rainy street, Milo under awning; 2) finds glowing lantern; 3) light "
    "fills his face; 4) rain slows, glow spreads; 5) carries lantern home; 6) warm "
    "window glow, rain fades.\n"
    "CHECK: same seed, lock and grade (teal shadows, amber highlights) every scene "
    "- if one drifts, regenerate the scene, never the lock."
)

# Control chars are forbidden except the LF (0x0A) line breaks this
# multi-line formula itself uses; U+2028/U+2029 line separators stay banned.
_FORBIDDEN = (set(range(0x00, 0x20)) - {0x0A}) | {0x7F, 0x85, 0x2028, 0x2029}


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} chars, over gate {MAX_CHARS}")
    if len(text) + 1 > MAX_CHARS:
        # The gate counts the written file, including the trailing newline.
        raise ValueError("entry text plus trailing newline exceeds gate")
    bad = sorted({ord(c) for c in text if ord(c) in _FORBIDDEN})
    if bad:
        raise ValueError(f"entry text has forbidden chars: {[hex(c) for c in bad]}")
    return text


def main():
    text = validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
