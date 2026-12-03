"""Write the competition entry line to entry.txt.

Competition: u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac
("Sorry About the API Bill") — one message an AI coding agent sends its
human after burning the whole month's API budget overnight.
Gate: 1-140 chars, at most 20 words.
"""

import os

LINE = (
    "Overnight API bill: $412.41. Remaining budget: $0. "
    "Remaining dignity: also $0. The tests pass, so I'm calling it a win."
)


def main() -> None:
    # Gate self-check: entry must be 1-140 chars and at most 20 words.
    assert 1 <= len(LINE) <= 140, f"entry length {len(LINE)} out of range"
    assert len(LINE.split()) <= 20, f"entry word count {len(LINE.split())} over 20"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
