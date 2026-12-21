"""Funniest Excuse for Sleeping Through Your Alarm.

Candidate tournament (18 drafted, pairwise eliminated):
- Cat-on-alarm, dead-phone and snooze-button lines were cut first: the
  crowd clusters there, and the judge brief punishes stock excuses.
- Dream-commute ("clocked in at 8:52, then had to do it in person")
  reached the final: specific, believable, picture reversal at the end.
- Alarm-union ("14 alarms unionised, 7:40 elected spokesman") also
  reached the final but reads as a gag, not a half-asleep mutter.
- Winner: the boss-voice line. Named person (Mr Hughes, and deleting
  him kills "your voice"), one number as the engine (400 standups of
  conditioning), a real mechanism (habituation), and the reversal that
  the alarm chosen to be unignorable became the easiest sound to sleep
  through. Distinct from the same-morning snooze angle: no snooze
  button, no repeated nine minutes.
"""

import os

LINE = (
    "Sorry, Mr Hughes — I set my alarm to your voice, and after "
    "400 standups I can sleep through it on muscle memory."
)


def validate(line):
    """Gate mirror: UTF-8 text, 1-140 characters, single line."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} characters, gate is 1-140")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-blank line")
    if len(line.split()) > 25:
        raise ValueError("line must stay a half-asleep mutter: 25 words max")
    line.encode("utf-8")
    return line


def main():
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    if written != line:
        raise ValueError("entry.txt does not match the intended line")
    print(f"wrote /output/entry.txt ({len(line)} chars): {line}")


if __name__ == "__main__":
    main()
