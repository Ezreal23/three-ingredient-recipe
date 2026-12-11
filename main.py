#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive — make.fun entry.

Writes one recipe line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt): a single line of 1-160 characters.

The dish is the Roman classic built from exactly three bought
ingredients — spaghetti, Pecorino, black pepper — and the trick
that makes it taste like a restaurant plate is technique, not
shopping: toast the cracked pepper dry until it perfumes the pan,
then toss everything off the heat with starchy pasta water so the
cheese melts into a glossy emulsion instead of clumping. Exact
amounts make it cookable tonight; the emulsion is the luxury.
"""

import os

LINE = (
    "Cacio e pepe: 200g spaghetti, 100g grated Pecorino, "
    "2 tsp cracked black pepper toasted dry, tossed off the heat "
    "with starchy pasta water into a glossy sauce."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if "  " in LINE:
        raise SystemExit("entry line has a double space: tighten the wording")
    if LINE != LINE.strip():
        raise SystemExit("entry line has leading or trailing whitespace")
    # The brief names exactly three ingredients and one trick: the
    # program refuses to ship a line that drops any of them.
    for required in ("spaghetti", "Pecorino", "black pepper", "off the heat"):
        if required not in LINE:
            raise SystemExit(f"entry line is missing {required!r}")
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"entry line is {len(LINE)} chars, must be 1..160")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read the output back and prove it would pass the gate: strict
    # UTF-8, exactly one trailing newline, one line of 1-160 chars.
    with open(path, "rb") as f:
        written_bytes = f.read()
    if not written_bytes.endswith(b"\n") or written_bytes.endswith(b"\n\n"):
        raise SystemExit("entry.txt must end with exactly one newline")
    written = written_bytes.decode("utf-8")  # strict: raises on bad bytes
    if written != LINE + "\n":
        raise SystemExit("entry.txt does not match the line")
    if not 1 <= len(written.rstrip("\n")) <= 160 or not written.strip():
        raise SystemExit("entry.txt fails the gate: one line of 1..160 chars")


if __name__ == "__main__":
    main()
