"""The Funniest 2030 Prediction in One Line — entry writer."""

import os
import stat
from pathlib import Path

LINE = (
    "2030 headline: Self-driving buses cut traffic 30%; "
    "grandmas still arrive at the stop 40 minutes early, just in case."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 160, f"entry is {len(LINE)} chars, limit is 160"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    entry_path.chmod(0o644)

    written = entry_path.read_text(encoding="utf-8").strip()
    assert written == LINE, "read-back does not match LINE"
    assert stat.S_IMODE(entry_path.stat().st_mode) == 0o644
    print(written)


if __name__ == "__main__":
    main()
