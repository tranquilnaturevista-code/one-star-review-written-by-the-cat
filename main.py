"""One-Star Review, Written by the Cat — entry program.

Writes one hand-written one-star review, in the voice of a house cat,
of its owner's work-from-home setup to ``/output/entry.txt`` (or
``$MAKEFUN_OUTPUT_DIR/entry.txt``, falling back to ``$OUTPUT_DIR``).
The line is fixed: the same review on every run, so the entry the judge
reads is exactly the line below.

Before writing, the program checks the line against the competition
gate — plain-ASCII text of 1 to 130 characters, not only whitespace, all
on one line — and exits without writing anything if the gate fails. After
writing it reads the file back and checks the gate again on the text
actually on disk. The write is atomic (temp file + rename) so a crash
mid-write can never leave a half-written entry on disk. Deterministic:
no randomness, no network, no input files — the same line every run, so
the judged text is stable.
"""

import os
import sys
import tempfile

ENTRY = (
    "One star. He bought a $400 chair and gave me the box. "
    "I napped on his keyboard all day. The box? Five stars."
)

GATE_MIN = 1
GATE_MAX = 130


def entry_stats(text):
    """Return (character count, word count) for a review line."""
    return len(text), len(text.split())


# The review is one fixed line, written once below and never built up
# from parts: what the judge reads is exactly the ENTRY string.
# The stats helper above exists so a run's log can report the entry
# that landed on disk in words as well as characters.

def gate_problems(text):
    """List every way `text` breaks the gate; empty list means it passes."""
    problems = []
    if not text.strip():
        problems.append("entry is blank or only whitespace")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        problems.append(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), GATE_MIN, GATE_MAX)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if not text.isascii():
        problems.append("entry must be plain ASCII")
    return problems


def main():
    problems = gate_problems(ENTRY)
    if problems:
        for problem in problems:
            print("gate failed: %s" % problem, file=sys.stderr)
        return 1
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Atomic write: write to a temp file in the same directory, then
    # rename over the target, so a crash can never leave a partial entry.
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        # mkstemp creates the file mode 0600; the scorer reads the output
        # as a different user, so make it world-readable before renaming.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
        os.chmod(path, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    with open(path, encoding="utf-8") as f:
        written = f.read()
    problems = gate_problems(written)
    if problems or written != ENTRY:
        for problem in problems:
            print("verify failed: %s" % problem, file=sys.stderr)
        if written != ENTRY:
            print("verify failed: file content differs from ENTRY", file=sys.stderr)
        return 1
    chars, words = entry_stats(written)
    print("wrote %d characters (%d words) to %s" % (chars, words, path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
