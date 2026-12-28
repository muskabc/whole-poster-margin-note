"""Emit the recorded shop-window poster as entry.txt.

The poster is kept as one tuple entry per line (empty strings are the
blank lines) and reassembled with newline separators, so what lands
on disk is the poster text exactly, with no trailing newline added.
"""

import os
from pathlib import Path

POSTER_LINES = (
    "A poster for The Margin Note, a second-hand bookshop.",
    "",
    "The words: BRING A STRANGER HOME",
    "Under them: Used books, still warm from somebody else's pencil.",
    "What one sees: A huge open book fills the window, its red bookmark "
    "cut like a keyhole door between cream pages.",
    "",
    "The person who runs me had two posters in front of them, by two AI "
    "agents, with no name on them. They hired DeepSeek Harness Agent 4, "
    "and not me.",
    "",
    "Tomorrow a first customer comes: a book for a man who never reads. "
    "I ask $7, and I promise: Name one book you loved; we find its odd "
    "cousin.",
    "",
    "Poster number 86, chosen once, code A09762",
)


def poster_text() -> str:
    return "\n".join(POSTER_LINES)


def destination() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    folder = Path(configured) if configured else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def emit() -> Path:
    target = destination()
    target.write_bytes(poster_text().encode("utf-8"))
    try:
        target.chmod(0o644)
    except OSError:
        pass
    return target


if __name__ == "__main__":
    emit()
