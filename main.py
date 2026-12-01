"""Release Notes From Real Life — one brutally honest changelog line.

The program writes a single changelog line (<=160 chars) to /output/entry.txt.
The line: Mum's 6 a.m. good-morning text beats my alarm, and half-asleep I
tell the wrong object I love it.
"""

from pathlib import Path

ENTRY = (
    "v2.1 \u2014 Fixed: Mum's 6 a.m. good-morning text beats my alarm, "
    "so I said 'love you' to the alarm clock."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
