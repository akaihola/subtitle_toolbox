from pathlib import Path

import srt


def split_srt_lines(srt_path: Path) -> None:
    """Split single-line subtitles into two lines."""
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
                    sub.content = f"{line[:split_pos]}\n{line[split_pos + 1 :]}"

    with output_path.open("w", encoding="utf-8") as f:
        composed_subs = srt.compose(subs)
        chars_written = f.write(composed_subs)

    print(f"Wrote {output_path} ({chars_written} characters)")
