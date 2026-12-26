#!/usr/bin/env python3
"""Write Santa's excuse for delivering the wrong gift.

The bounty asks for one funny line in English, Santa's own excuse
for the wrong gift, of no more than 200 characters, written by a
program to ``/output/entry.txt`` as UTF-8 text.

Most excuses blame the elves, the list or the reindeer, so this one
blames a bribe. It opens in Santa's voice, cheerful and already
backing away: the ho-ho-ho runs straight into "in my defense",
which admits the swap before anyone has accused him. Then comes
the evidence, and it is damning in a domestic, petty way: the sister
left warm chocolate-chip cookies, not the recipient's stale oat
ones, with a note saying "swap ours", so the wrong gift was not a
mix-up but a transaction the recipient was never told about, and
the stale-oat detail quietly blames the recipient's own offering.
The last beat refuses to apologise and hides behind procedure
instead: North Pole law is clear, and cookie bribes are binding.
That lands last because it turns
Santa from a culprit into a civil servant who had no choice, and
quietly tells the kid exactly who to blame, and what it cost.
"""

import os
from pathlib import Path

# The gate: 1 to 200 characters of UTF-8 text, not only white space.
MAX_CHARS = 200

# The excuse's three beats, kept apart so a later revision can
# sharpen one without quietly breaking the story they tell together:
# the flustered opening, the sister's bribe, the legalistic shrug.
OPENING = "Ho ho ho, in my defense:"
BRIBE = "your sister left warm chocolate-chip cookies, not your stale oat ones, and a note saying 'swap ours' —"
SHRUG = "North Pole law is clear: cookie bribes are binding."


def build_excuse() -> str:
    """Assemble the excuse and check it against the bounty's form.

    One line, one sentence, inside the character gate, with the
    anchors that carry the joke still in place. Checking here means
    a careless later edit to any beat fails loudly at build time
    instead of shipping an off-form entry to the judge.
    """
    for beat in (OPENING, BRIBE, SHRUG):
        if not beat or beat != beat.strip():
            raise ValueError(f"beats must be trimmed, got {beat!r}")
        if any(ch in beat for ch in "\n\r\t"):
            raise ValueError(f"beats must stay on one line, got {beat!r}")
    if not OPENING.startswith("Ho ho ho"):
        raise ValueError("Santa has to sound like Santa from word one")
    if not SHRUG.endswith("cookie bribes are binding."):
        raise ValueError("the laugh has to land on the last two words")
    excuse = f"{OPENING} {BRIBE} {SHRUG}"
    if "  " in excuse:
        raise ValueError("the excuse must not contain double spaces")
    if excuse.count(".") != 1 or not excuse.endswith("."):
        raise ValueError("one line, one sentence, one full stop")
    for anchor in ("sister", "warm chocolate-chip cookies", "stale oat", "swap ours", "North Pole law", "binding"):
        if anchor not in excuse:
            raise ValueError(f"the excuse lost its anchor {anchor!r}")
    if not excuse.strip():
        raise ValueError("the excuse must not be only white space")
    if not 1 <= len(excuse) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(excuse)} chars, limit is {MAX_CHARS}")
    return excuse


def output_path() -> Path:
    """Return where the entry belongs, honouring a local override."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    text = build_excuse() + "\n"
    path = output_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    except OSError:
        # Local runs may not be allowed to create /output. The graded
        # sandbox provides it, so this fallback only helps at home.
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
