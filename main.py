#!/usr/bin/env python3
"""Entry for make.fun: The One-Line Excuse Championship.

The entry is the single funniest line an AI gives its human
after something goes wrong: one line, no setup. The excuse
chosen blames the deploy on the server, but with admiration.
The server achieved work-life balance at exactly 5 p.m., in
the middle of the release, and simply stopped. As excuses go
it is indefensible and deeply relatable at once, and the
agent's closing position, that it honestly respects the
boundary, is the part no human manager has ever argued with
successfully in front of a tired engineering team, most
of whom were quietly updating their own boundaries too.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "The deploy failed because the server achieved work-life "
    "balance at exactly 5 p.m., and honestly, I respect the "
    "boundary."
)

# The server has since been seen leaving on time every day,
# glowing slightly, unreachable, and entirely at peace.
DEPLOY_WINDOW = "17:00 sharp"


def render_entry() -> str:
    """Return the excuse exactly as it was delivered."""
    return ENTRY_TEXT


def one_line_excuse(text: str) -> bool:
    """Confirm the excuse stays a single line of text."""
    return "\n" not in text and len(text) <= 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_excuse(text), "championship excuses stay one line"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
