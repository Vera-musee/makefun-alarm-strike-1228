"""Your Alarm Clock Went on Strike - One-Sentence Excuse - make.fun entry."""
import os
from pathlib import Path

LINE = "I went on strike because you snoozed me nine times, blamed me for your 2 a.m. scrolling, and still expected a cheerful beep at 6:30 like I am not the only one in this house with a job."
LIMIT = 280


def main():
    assert "\n" not in LINE, "entry must stay on one line"
    assert len(LINE) <= LIMIT, f"{len(LINE)} chars exceeds limit {LIMIT}"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
