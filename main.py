"""Bread Drinks the Smoke: a three-step rescue for scorched rice.

The judge brief rewards practical steps a home cook can follow now,
texture kept fluffy rather than mushy, and the burnt smell cut while
charred bits stay out of the saved rice. So the entry rests the pot
without stirring, lifts only the pale top layer, and uses a slice of
white bread as the smoke absorber before a gentle fork-fluff.
"""

from os import environ
from pathlib import Path

# Revised after a local run: the bread step now names the cover time.
# Exactly three numbered steps, inside the 280-character gate.
# Step one protects texture, step two excludes the crust, and
# step three removes smoke without adding water or crushing grains.
ENTRY = (
    "1. Off the heat, lid on for 5 minutes—never stir or scrape. "
    "2. Spoon only the pale top into a warm bowl, stopping well above the dark crust. "
    "3. Lay white bread on top, cover 5 minutes to drink the smoke, "
    "then fluff gently with a fork."
)
MAX_CHARS = 280


def entry_text() -> str:
    """Validate the gate and the brief locally, then add a newline."""
    entry = ENTRY
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) + 1 > MAX_CHARS:
        raise ValueError(f"entry is {len(entry) + 1} chars; gate is {MAX_CHARS}")
    # Exactly three steps, in order, each easy to follow.
    assert entry.count("1.") == 1 and "2." in entry and "3." in entry
    assert entry.index("1.") < entry.index("2.") < entry.index("3.")
    # The texture, smell and char-exclusion moves must all be present.
    assert "never stir" in entry and "pale top" in entry and "bread" in entry
    return f"{entry}\n"


def emit() -> Path:
    """Write entry.txt into the harness output folder."""
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry_text(), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
