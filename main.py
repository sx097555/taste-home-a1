"""Taste of Home: one line, one trick.

The trick is mayo on the outside instead of butter: it browns slower
and more evenly, so the crust turns shatter-crisp before the cheese
has a chance to leak. The triangles are non-negotiable.
"""

import os

ENTRY = "Grilled cheese: mayo, not butter, on the outside, low in Mom's cast-iron till the crust shatters and the cheese pulls — cut corner-to-corner, Dad swears triangles taste 30% more like Saturday."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
