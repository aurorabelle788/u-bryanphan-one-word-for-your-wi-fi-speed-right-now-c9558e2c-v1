"""One word for my Wi-Fi speed right now, plus a punchy note.

Draft pick: a slow, vivid word and a short note with a picture in it.
The note must stay at eight words or fewer; the whole entry fits
comfortably inside the 180-character gate.
"""

import os

# Revised pick: snail comparisons are the obvious joke everyone reaches
# for, so they land soft. "Medieval" plus a monk hand-copying the webpage
# is more specific and surprising, the picture snaps in at once, and the
# note is shorter (six words) -- every word earns its place.
WORD = "Medieval"
NOTE = "A monk copies my webpage by hand"


def entry_text() -> str:
    """Assemble the one-word verdict and its note."""
    return f"{WORD}. {NOTE}."


def main() -> None:
    text = entry_text()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        # Local fallback when /output is not writable (dev runs).
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
