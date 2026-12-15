"""Write the entry text to the grader's output directory."""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    payload = (here / "entry.txt").read_bytes()
    if not payload.strip():
        raise SystemExit("entry.txt is empty")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # /output is a mount: clear its contents, never remove the directory.
    for child in output_dir.iterdir():
        if child.is_file() and not child.name.startswith("."):
            child.unlink()
    (output_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
