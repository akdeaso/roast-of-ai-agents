import os
import sys

LINE = "An AI agent is a pitch deck that learned to type: millions raised to do slowly and confidently what a cron job did silently for free."
MAX_CHARS = 160


def validate(text):
    if not text or not text.strip():
        raise ValueError("line is blank")
    for ch in text:
        if ord(ch) < 32 or ord(ch) in (127, 133, 8232, 8233):
            raise ValueError(
                "line contains a control or line-separator character U+%04X" % ord(ch)
            )
    if len(text) > MAX_CHARS:
        raise ValueError("line is over %d characters" % MAX_CHARS)
    return text


def main():
    try:
        line = validate(LINE)
    except ValueError as exc:
        print("refusing to write entry: %s" % exc, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
