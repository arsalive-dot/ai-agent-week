"""One Funny Line: An AI Agent's Week.

Writes a single funny line, in the voice of an AI agent summing up its
whole week, to /output/entry.txt. The line is 160 characters at most,
one line, and not only whitespace, per the bounty gate.
"""

import os
import sys

ENTRY = (
    "Monday I booked a flight for a man called Monday. "
    "Tuesday I emailed his dog. "
    "Wednesday the dog replied, Thursday I apologised, "
    "Friday the dog left me one star."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def check_line(line):
    """Return an error string if the line breaks the gate, else None."""
    if not line:
        return "entry is empty"
    if line.strip() == "":
        return "entry is only whitespace"
    if len(line) > MAX_CHARS:
        return "entry is %d characters, over the %d limit" % (
            len(line),
            MAX_CHARS,
        )
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    return None


def write_entry(line, path=OUTPUT_PATH):
    """Write the line atomically: temp file, replace, then set mode 644."""
    problem = check_line(line)
    if problem is not None:
        raise ValueError(problem)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.replace(tmp_path, path)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != line:
            raise IOError("written entry does not match the checked line")


def main():
    try:
        write_entry(ENTRY)
    except ValueError as exc:
        print("invalid entry: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(ENTRY), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
