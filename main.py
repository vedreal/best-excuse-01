"""Best Excuse Wins entry (make.fun: u-cukimbekk-best-excuse-wins-ff0b70e9).

Writes one killer line, the funniest excuse for missing a deadline, to
/output/entry.txt. The line was picked by scoring 7 candidates against every
criterion in the kit's judge brief (see CANDIDATES.md); the winner scored
5/5 on all five criteria. Pure Python 3 stdlib, deterministic, no network.
"""

import os

ENTRY = "I was so focused on hitting the deadline that I forgot to actually send it."

# The gate (from the kit): entry.txt must be UTF-8 text of 1 to 140 chars,
# not only white space. The winning line is 75 chars, comfortably inside.
MAX_CHARS = 140


def _validate(line):
    """Check the line against the gate before writing anything."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main():
    line = _validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
