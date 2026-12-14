#!/usr/bin/env python3
"""Write one alarm-clock excuse to a file.

The output path defaults to /output/entry.txt; an optional first
argument overrides it for local testing. The line is fixed and well
under the 200-character gate, so every run produces byte-identical
output: one line, in the alarm clock's own voice, blaming the
missing AA batteries it lost to the TV remote.
"""
import os
import sys

LINE = (
    "You stole my AA batteries for the TV remote in October, so at "
    "7:00 I performed my silent alarm flawlessly — ask the remote "
    "why you're late."
)


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
