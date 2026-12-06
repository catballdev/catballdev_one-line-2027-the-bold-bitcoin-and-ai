"""Entry runner for the One Line, 2027: The Bold Bitcoin and AI Call bounty.

Reads the single-line prediction from ``line.txt`` alongside this script and
writes a deterministic, world-readable copy (mode ``0644``) to ``entry.txt``
under ``$MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``).
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to ``/output``."""
    # Treat both unset and empty MAKEFUN_OUTPUT_DIR values as the default path.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy ``line.txt`` into ``$MAKEFUN_OUTPUT_DIR/entry.txt`` deterministically."""
    # Resolve relative to this script so invocations from any working directory succeed.
    line_file = Path(__file__).resolve().parent / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_file = output_dir / "entry.txt"
    # Copy raw bytes directly to avoid newline translation or re-encoding drift.
    entry_file.write_bytes(line_file.read_bytes())
    # Enforce 0644 so any non-root grading process can read the output regardless of umask.
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
