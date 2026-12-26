"""One-line recipe for the perfect pancakes (make.fun entry).

Writes the single recipe line to /output/entry.txt. The line carries
every field the brief names: flour-to-liquid ratio, leavening with its
acid (soda + buttermilk), rest time, pan heat, the bubble flip cue,
and one memorable trick (frozen butter grated on before the flip).
"""

import os

ENTRY = (
    "Mix 200g flour:240ml buttermilk, 2 tsp baking powder, ½ tsp soda, "
    "1 egg, 15g sugar, 3g salt; rest 5 min, fry 80ml scoops at 190C, "
    "grate 5g frozen butter as bubbles pop open, flip once for lacy edges."
)

OUTPUT_PATH = "/output/entry.txt"

# Every field the brief names must survive any future edit of ENTRY:
# ratio, leavening, acid, rest, pan heat, flip cue, and the trick.
REQUIRED_FIELDS = (
    "200g flour:240ml buttermilk",
    "baking powder",
    "soda",
    "rest 5 min",
    "190C",
    "bubbles pop open",
    "frozen butter",
)


def validate(entry: str) -> None:
    if "\n" in entry or not entry.strip():
        raise ValueError("entry must be one non-empty line")
    if len(entry) > 200:
        raise ValueError(f"entry is {len(entry)} characters, over the 200 cap")
    missing = [field for field in REQUIRED_FIELDS if field not in entry]
    if missing:
        raise ValueError(f"entry is missing required fields: {missing}")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
