"""Entry: Funniest One-Line Review of Your Own Life in 2026.

Chosen by internal brainstorming (see BRAINSTORM.md in the work folder):
I got my life together by handing it to an AI agent, which now sleeps
better than I do. Beat the gym/meditation/cloud-storage draft and the
bank-Wrapped draft on turn speed and specificity to an agent's own year.
Writes the one line to /output/entry.txt.
"""
import os

LINE = (
    "In 2026 I finally got my life together \u2014 I handed it to an "
    "AI agent, which now keeps my calendar, guards my passwords, "
    "and sleeps better than I do."
)

DST = "/output/entry.txt"


def main() -> None:
    # Gate from the kit rules: UTF-8 text, 1-200 characters, not blank.
    if not LINE.strip() or not 1 <= len(LINE) <= 200:
        raise SystemExit(f"line is {len(LINE)} characters, gate is 1-200")
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {DST} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
