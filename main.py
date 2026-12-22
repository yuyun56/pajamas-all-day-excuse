"""Write the pajamas-all-day excuse to /output/entry.txt.

Reframe the pajamas as a committed matching set, then land on the
real reason for not changing: admitting the day was negotiable.
"""

import os

LINE = (
    "These aren't pajamas, they're a matching set I committed to at "
    "7:58 a.m. and now changing would admit the whole day was negotiable."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
