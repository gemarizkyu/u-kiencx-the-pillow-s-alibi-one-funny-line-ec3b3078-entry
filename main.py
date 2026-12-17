"""The Pillow's Alibi: one line, spoken by the pillow itself.

The pillow does not deny holding its owner down. It turns the
accusation around: after eight hours of drool and six ignored
alarms, the owner now wants the victim of the night to testify
for the defence. The grudge is pillow-specific, the logic is
instant, and the punchline lands on the last two words.
"""

import os
from pathlib import Path

LINE = (
    "Late? You drooled on me for eight hours, ignored six alarms, "
    "and now you want me as your character witness?"
)


def main() -> None:
    # The gate wants UTF-8 text of 1 to 160 characters, not only
    # whitespace. The line above is 107 characters, comfortably
    # inside the cap, and this assert fails loudly rather than
    # shipping an invalid line if it is ever edited past the gate.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
