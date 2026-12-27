#!/usr/bin/env python3
"""One-line excuse for make.fun Sorry I'm Late contest."""

import os


def main():
    # Write the excuse to /output/entry.txt
    os.umask(0o022)
    excuse = "Sorry I'm late; my alarm clock and I had a fight."
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w") as f:
        f.write(excuse)


if __name__ == "__main__":
    main()