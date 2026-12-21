"""What the Fridge Grumbles at 2 AM — one-liner entry.

Three candidates considered (each one line, at most 139 characters):
1. "2 a.m.: you stand in my light, barefoot, judging the leftovers I kept
   alive for you — close me, I'm humming your secrets cold."
   Evocative, but the grievance is a little diffuse.
2. "Again? You open me at 2 a.m., stare past the milk, sigh at nothing,
   and leave my cold spilling like I asked to be your night-light."
   Clear scene, though "night-light" is a fairly familiar fridge joke.
3. The counting version below. It wins because the fridge literally
   tallies what it has been left holding — pickles, an ex's hot sauce,
   one brave egg — so the complaint feels specific and lived-in, and
   the closing hope that dinner changed its mind lands as the punchline.

Chosen: candidate 3, the inventory-counting grumble.
"""

from pathlib import Path

ENTRY = (
    "I counted in the dark: three pickles, your ex's hot sauce, "
    "one brave egg — still you open me at 2 a.m., praying dinner changed its mind."
)

MAX_LENGTH = 139


def validate(text: str) -> str:
    """Return text unchanged if it is a valid single-line entry."""
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError(f"entry must be 1-{MAX_LENGTH} characters, got {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return text


def write_entry(text: str) -> Path:
    """Write the entry to /output/entry.txt, with a local fallback.

    Only the output directory's contents are touched: the directory is
    created if missing (exist_ok), never removed or chmodded, because
    in the grader /output is a mount owned by another user.
    """
    line = validate(text) + "\n"
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(line, encoding="utf-8")
        return target
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(line, encoding="utf-8")
        return fallback


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
