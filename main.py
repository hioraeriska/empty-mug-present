import os
from pathlib import Path

OPENING = "3pm. I'm empty, you've nodded through Dana's muted call "
MIDDLE = "for 11 minutes, and she just asked you to present. "
TEXT = OPENING + MIDDLE + "Refill me."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
