"""One Line: The Fridge at Midnight.

Writes a single sentence (at most 280 characters) to entry.txt inside
the output directory. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable when it is set, and falls
back to /output for the make.fun grader.
"""

import os
from pathlib import Path

# Parent revision pass (sweep 09:19 WIB): kept the respawn twist and
# trimmed nothing — the 206-character line already sits well inside
# the 280-character gate with all seven specifics intact.

# Craft notes: the setup names a person, a labelled dish and an exact
# time before the first comma, so the scene is concrete immediately.
# The inventory that follows (pickles, battery, sticky note) is the
# disappointment, and the respawn wait is the payoff — no fridge
# light, no diet vow, no generic judging leftovers anywhere in it.


# The winning line, picked from ten candidates by pairwise comparison.
# It packs seven specifics into one sentence: the exact time 12:07,
# Dave, his labelled lasagna, 3 pickles, a dead AA battery, his
# passive-aggressive sticky note, and a 40-second wait. The twist is
# the respawn: closing the fridge and waiting for food to reappear,
# as if the kitchen were a game server reloading the good loot.
LINE = (
    "I opened the fridge at 12:07 for Dave's labelled lasagna, "
    "found only 3 pickles, a dead AA battery and his "
    "passive-aggressive sticky note, so I closed it and waited "
    "40 seconds like the lasagna might respawn."
)


def main() -> None:
    """Validate the line and write it to the entry file."""
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"
    assert LINE.endswith("."), "the entry is one sentence"
    assert LINE.count(".") == 1, "the entry is exactly one sentence"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {entry_path}")


if __name__ == "__main__":
    main()
