"""Write the one-line explanation for renaming every variable to data2.

Standard library only. Writes exactly one line to /output/entry.txt
(or $MAKEFUN_OUTPUT when set, for local testing), world-readable.
"""

import os

LINE = (
    "I renamed every variable to data2 because the codebase had 47 names "
    "for the same value, so I resolved the naming conflict the only fair "
    "way: I deleted all of them."
)


def main():
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
