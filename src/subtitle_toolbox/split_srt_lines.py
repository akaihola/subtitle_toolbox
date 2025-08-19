#!/usr/bin/env python

import argparse
from pathlib import Path
from typing import cast

import srt


def main() -> None:
    parser = argparse.ArgumentParser(description="Split single-line subtitles.")
    _ = parser.add_argument("srt_path", type=Path, help="Path to the SRT file")
    args = parser.parse_args()

    srt_path: Path = cast("Path", args.srt_path)
    output_path = srt_path.with_suffix(".2-line.srt")

    with srt_path.open("r", encoding="utf-8") as f:
        subs = list(srt.parse(f.read()))

    for sub in subs:
        lines = sub.content.splitlines()
        if len(lines) == 1:
            line = lines[0]
            midpoint = len(line) // 2
            if midpoint > 0:
                # Find the last space before the midpoint
                split_pos = line.rfind(" ", 0, midpoint)
                if split_pos != -1:
                    sub.content = line[:split_pos] + "\n" + line[split_pos + 1 :]

    with output_path.open("w", encoding="utf-8") as f:
        chars_written = f.write(srt.compose(subs))

    print(f"Wrote {output_path} ({chars_written} characters)")


if __name__ == "__main__":
    main()
