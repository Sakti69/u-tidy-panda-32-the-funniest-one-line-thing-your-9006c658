#!/usr/bin/env python3
import pathlib

# Dying-laptop last words, revised: "3 a.m." makes the history specific,
# and the final three words ("I saved it") flip never-judged into a threat.
LINE = (
    "Remember me kindly: at 1% I still never judged "
    "your 3 a.m. search history. I saved it."
)
OUTPUT_PATH = pathlib.Path("/output/entry.txt")


def emit_line() -> None:
    # Gate: UTF-8 text, 1-120 characters, not only white space, one line.
    assert 1 <= len(LINE) <= 120
    assert LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.encode("utf-8").decode("utf-8") == LINE
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    emit_line()
