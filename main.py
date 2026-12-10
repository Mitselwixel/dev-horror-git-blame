import os
from pathlib import Path

ENTRY = "Git blame showed my name on the line that deleted production, committed three days from now."


def main() -> None:
    """Write the one-sentence entry to the configured output directory."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(f"{ENTRY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
