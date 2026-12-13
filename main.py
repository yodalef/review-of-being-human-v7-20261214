"""Emit a single-sentence review of the human experience."""

import os
from pathlib import Path

# The gate caps the review at 180 characters, stars included.
CEILING = 180

verdict = (
    "Wave feature fires for strangers waving behind me, "
    "then emergency-patches into fixing my hair: ★★☆☆☆"
)


def emit() -> None:
    if len(verdict) > CEILING:
        raise ValueError(f"review runs {len(verdict)} chars, over {CEILING}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(verdict + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
