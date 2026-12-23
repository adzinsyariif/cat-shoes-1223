import os
from pathlib import Path

LINE = (
    "Late for standup: my cat turned both shoes into her heated throne, "
    "hasn't blinked in 10 minutes, and HR has no policy for negotiating "
    "with my tiny landlord."
)


def main() -> None:
    assert 1 <= len(LINE) <= 159, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
