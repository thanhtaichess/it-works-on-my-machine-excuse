import os
from pathlib import Path

ENTRY = "My machine had the undocumented .env, a cache from March, and one careful click; production had a fresh deploy, a double-click, and the CEO at 9 a.m."


def main() -> None:
    # Self-check the gate before writing: one line, 1-200 chars, not blank.
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
