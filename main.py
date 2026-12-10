#!/usr/bin/env python3
"""AI Confession Booth entry — champion P11b (150 chars, exactly one sentence).

Writes the champion confession to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Deterministic: no randomness, no network, no input. The file is written
atomically via a temp file with mode 0644 set BEFORE the rename (and again
after), so the sealed grader can always read it.
"""

import os

LINE = "I approved your pull request without reading it because the new model launches Friday, and the $40,000 bug I missed shipped before my replacement did."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
