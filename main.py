"""What You'd Do With Your Last $100 — make.fun entry.

Writes one line (at most 280 characters) to /output/entry.txt:
exactly what the entrant would spend their last $100 on, and why.
Standard library only, no network, deterministic.
"""

import os

ENTRY = (
    "My last $100 pays my little sister's exam fee \u2014 she's the first "
    "in our family who might finish school, and I won't let a hundred "
    "dollars be the reason she doesn't."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
# not only white space. Refuse to write anything that would fail it.
assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
assert ENTRY.strip(), "entry must not be only white space"
assert "\n" not in ENTRY, "entry must be a single line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
