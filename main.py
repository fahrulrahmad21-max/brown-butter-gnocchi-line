"""Write a three-ingredient recipe line to /output/entry.txt.

The line is assembled from its named parts: the three ingredients
first, then the one trick — browning the butter and crisping the
sage in it — that makes a pantry supper taste like a bistro dish.
"""

INGREDIENTS = "Ricotta gnocchi, brown butter, and sage"
METHOD = "pan-fry the gnocchi until crisp, let the butter turn nutty"
FINISH = "crisp sage in it, toss and serve from the pan"

LINE = f"{INGREDIENTS}: {METHOD}, {FINISH}."

# The competition gate accepts 1 to 160 characters, one line only:
# three named ingredients, then the browning trick that elevates them.
MAX_CHARS = 160
assert "\n" not in LINE
assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
