import os
from pathlib import Path

LINE = "You owe rent for that head-shaped dent: 8 hours a night, 3 years running. This morning I collected 47 minutes."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
