"""The Best Meal You Ever Had.

Writes one original sentence to /output/entry.txt: a
memory of braised pork belly at my grandmother's table,
rain on the tin roof, and a pot emptied in silence.
The sentence is concrete, personal, and under 200 characters,
so it stands alone as one vivid meal memory.
"""

import os

# The entry: one sentence about the best meal I ever had.
ENTRY = "At my grandmother's kitchen table, the pork belly braised in soy and rock sugar fell apart on my tongue while rain hammered the tin roof, and nobody spoke until the pot was empty."

# The gate requires 1 to 200 characters of UTF-8 text.
assert 1 <= len(ENTRY) <= 200


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
