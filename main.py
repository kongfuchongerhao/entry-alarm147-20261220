"""Funniest one-line alarm clock review: writes the line to /output/entry.txt."""

import os

LINE = (
    "5/5: screams at 6:30 until slapped, then sells me nine minutes "
    "of my own sleep back — flawless nightstand extortionist."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
