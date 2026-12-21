"""Santa's late-delivery excuse: one line to /output/entry.txt."""

import os

# Revised after judging 24 candidates: three short beats, exact time and
# total laps kept, explanation cut, cold standoff verdict last.
LINE = (
    "Sorry I'm late — your son watched the chimney till 2:47. "
    "I circled the roof 61 times. He blinked first."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
