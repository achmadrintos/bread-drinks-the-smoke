"""Bread Drinks the Smoke: make.fun bounty entry."""

from os import environ
from pathlib import Path

ENTRY = '1. Off the heat, lid on for 5 minutes—never stir or scrape. 2. Spoon only the pale top into a warm bowl, stopping well above the dark crust. 3. Lay white bread on top, cover 5 minutes to drink the smoke, then fluff gently with a fork.'
MAX_CHARS = 280


def entry_text() -> str:
    """Validate the gate locally, then add a trailing newline."""
    entry = ENTRY
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) + 1 > MAX_CHARS:
        raise ValueError(f"entry is {len(entry) + 1} chars; gate is {MAX_CHARS}")
    assert entry.count("1.")==1 and "2." in entry and "3." in entry
    assert "never stir" in entry and "bread" in entry
    return f"{entry}\n"


def emit() -> Path:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry_text(), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
