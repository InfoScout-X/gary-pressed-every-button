"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors.

Gate: /output/entry.txt, UTF-8, 1-160 characters.
"""

import os

ENTRY = 'I stopped between floors because Gary from 7 pressed every button, blamed me for the smell of his soup, and I needed one quiet minute to enjoy his panic.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: concrete grudge first (Gary, every button, the soup), machine voice throughout, and the petty payoff saved for the back half.
