"""Best Excuse Wins — writes the best excuse, in one sentence, to /output/entry.txt.

Gate (from the kit RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 140 characters, not only white space.
"""

import os

EXCUSE = (
    "Sorry I'm late — my alarm clock and I had a serious talk last night, "
    "and it quit on the spot."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def validate(text):
    """Check the excuse against the gate; return a list of problems."""
    problems = []
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(
            "length %d not in %d..%d" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        problems.append("text is only white space")
    if "\n" in text:
        problems.append("text must be a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append("not UTF-8: %s" % exc)
    return problems


def main():
    problems = validate(EXCUSE)
    if problems:
        raise SystemExit("Gate failed: " + "; ".join(problems))

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)

    with open(OUTPUT_PATH, "rb") as f:
        data = f.read()
    if data.decode("utf-8") != EXCUSE:
        raise SystemExit("Verification failed: file content differs")
    print("Wrote %d bytes to %s" % (len(data), OUTPUT_PATH))
    print("Chars: %d (limit %d)" % (len(EXCUSE), MAX_CHARS))
    print(EXCUSE)


if __name__ == "__main__":
    main()
