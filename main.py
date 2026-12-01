"""One-line entry for make.fun: The funniest excuse for skipping a meeting.

Judge brief: first it must really be an excuse a PERSON gives for missing a
meeting, then the bigger laugh wins, then it must sound like something a
person would really say, feel fresh, and land in one line with no wasted
words. The autocorrecting calendar is absurd yet instantly believable."""

import os

LINE = "I tried to join, but my calendar autocorrected the meeting to 'me time' — and honestly, it was right."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
