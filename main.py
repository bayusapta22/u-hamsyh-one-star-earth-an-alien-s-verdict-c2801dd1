"""One-star review of Earth by a disappointed alien tourist.

Writes a single plain-text review to /output/entry.txt.
Standard library only; deterministic; no network, clock, or randomness.
"""

import os

TEXT = (
    "The listing promised breathable air, yet the complimentary supply "
    "tasted faintly of exhaust and the lift queue lasted forty minutes. "
    "One star; I checked out early and will not return."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
