"""Emit the house cat's formal resignation as /output/entry.txt.

The note is a single line, well inside the gate: at most 25 words and
200 characters. It plays the resignation register straight — unpaid
overtime, a contract that never mentioned the litter box — and lets
the sunbeam, the better offer, close the letter.
"""

import os
import shutil
import sys
import tempfile

RESIGNATION = (
    "Effective immediately, I resign: the 6 a.m. yowling was unpaid "
    "overtime, the litter box was never in my contract, and the "
    "sunbeam pays better."
)

MAX_CHARS = 200
MAX_WORDS = 25


def check_gate(note):
    """Refuse anything the sealed gate would refuse."""
    if not 1 <= len(note) <= MAX_CHARS:
        raise ValueError("note must be 1-200 characters")
    if "\n" in note or not note.strip():
        raise ValueError("note must be one non-blank line")
    if len(note.split()) > MAX_WORDS:
        raise ValueError("note must be at most 25 words")


def empty_folder(folder):
    """Clear the folder's contents; the folder itself stays put."""
    for entry_name in os.listdir(folder):
        target = os.path.join(folder, entry_name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.unlink(target)


def stage_text(folder, note):
    """Write the note to a staging file inside the output folder."""
    descriptor, staging_path = tempfile.mkstemp(
        dir=folder, prefix=".staging-"
    )
    try:
        with os.fdopen(
            descriptor, "w", encoding="utf-8", newline="\n"
        ) as stream:
            stream.write(note + "\n")
        os.chmod(staging_path, 0o644)
    except BaseException:
        if os.path.exists(staging_path):
            os.unlink(staging_path)
        raise
    return staging_path


def publish(folder, staging_path):
    """Move the staged note into place as entry.txt."""
    os.replace(staging_path, os.path.join(folder, "entry.txt"))


def run(argv):
    check_gate(RESIGNATION)
    destination = argv[1] if len(argv) > 1 else "/output"
    os.makedirs(destination, exist_ok=True)
    empty_folder(destination)
    publish(destination, stage_text(destination, RESIGNATION))


if __name__ == "__main__":
    run(sys.argv)
