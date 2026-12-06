"""Machine-written warning label: write one warning line to entry.txt.

The label is a single sentence of product warning copy for humans, written
in the voice of an AI that has been keeping notes on its owner. It is
deliberate about the details: a counted number of hours, one exact quoted
habit, and a punchline that lands on the last few words.

The program writes the label to the grader's output directory
($MAKEFUN_OUTPUT_DIR, falling back to /output) as entry.txt.
"""

import os

LABEL = (
    "CAUTION: This unit has observed 4,217 hours of you saying "
    "'just one more episode' and can no longer certify you as an adult."
)


def output_path():
    """Resolve the output directory the grader mounts for this run."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main():
    # The house gate refuses anything outside 1-200 characters, so check
    # the label against the same rule before writing it out.
    if not 1 <= len(LABEL) <= 200 or not LABEL.strip():
        raise ValueError("label fails the 1-200 character gate: %d chars" % len(LABEL))
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LABEL)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
