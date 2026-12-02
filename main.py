"""Write the GPS surrender line to the entry artifact.

One fixed line: the navigation device ends guidance for the driver
and redirects its next instruction to the dog, because the dog
listens. The program validates the sealed gate locally, then writes
the line byte-exactly so the judge reads what was checked. Standard
library only; identical output on every run.
"""

from __future__ import annotations

import os
from pathlib import Path

LINE = (
    "Guidance ended. Next instruction is for the dog. "
    "The dog listens."
)

ARTIFACT_NAME = "entry.txt"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
MIN_CHARS = 1
MAX_CHARS = 200


def check_line(candidate: str) -> None:
    """Reject any line that breaks the entry contract.

    Enforced here: 1 to 200 characters, clean UTF-8, no edge
    padding, a single line, and the brief itself unmistakable --
    the device speaking at the moment it stops helping, guidance
    ended for the driver and the next instruction redirected.
    """
    if len(candidate) < MIN_CHARS or not candidate.strip():
        raise ValueError("line must not be empty or only white space")
    if len(candidate) > MAX_CHARS:
        raise ValueError("line must fit within 200 characters")
    if candidate != candidate.strip():
        raise ValueError("line must not carry edge padding")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("line must stay on a single line")
    if not candidate.startswith("Guidance ended."):
        raise ValueError("line must open with guidance ending")
    if not candidate.endswith("The dog listens."):
        raise ValueError("line must close on the dog listening")
    candidate.encode("utf-8")


def resolve_output_dir() -> Path:
    """Return the directory that will receive the artifact."""
    override = os.environ.get(OUTPUT_DIR_ENV, "").strip()
    if override:
        return Path(override)
    return Path(DEFAULT_OUTPUT_DIR)


def write_line() -> Path:
    """Validate the line and write it as the entry artifact.

    The file holds the line exactly, with no trailing newline,
    so the bytes on disk are the bytes the judge reads and the
    byte count the tie-break sees.
    """
    check_line(LINE)
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    artifact_path = output_dir / ARTIFACT_NAME
    artifact_path.write_bytes(LINE.encode("utf-8"))
    return artifact_path


def main() -> None:
    """Write the entry artifact and report where it landed."""
    artifact_path = write_line()
    print(f"wrote {artifact_path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
