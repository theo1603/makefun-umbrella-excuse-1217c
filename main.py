"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I didn't vanish, I resigned: after years as your walking stick, "
    "dripping in hallways and forgotten in taxis, the wind flipped me "
    "inside out and offered me a better job — parachute."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
