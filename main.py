#!/usr/bin/env python3
"""I Don't Cross a Picket Line — entry program.

Writes the funniest one-line excuse a robot vacuum could give for missing
a spot, to /output/entry.txt. Deterministic: the same bytes on every run,
no input, no randomness, no network. The line is 106 characters, inside
the gate's 1-120.

The excuse: the vacuum left the spot dirty because the dust bunnies
unionized, and it refuses to cross a picket line — not even for crumbs.
Spoken in the vacuum's own voice, in the first person: a small machine
treating a pile of dust like an organised workforce and itself like a
worker with principles. Rooted in the vacuum's own world (dust bunnies,
the spot, crumbs), with the joke landing on the last clause — "not even
for crumbs" — which needs no setup and no second sentence to explain.
"""

from pathlib import Path

ENTRY = (
    "I left that spot dirty \u2014 the dust bunnies unionized, and I don't "
    "cross a picket line, not even for crumbs.\n"
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters,
# not only white space, and a single line — the judge reads one line.
# Refuse to write anything that would fail it.
assert 1 <= len(ENTRY.strip()) <= 120, "entry must be 1-120 characters"
assert ENTRY.strip(), "entry must not be only white space"
assert "\n" not in ENTRY.strip(), "entry must be a single line"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
