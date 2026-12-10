"""Your Mom's Most Repeated Line — one line, word for word.

Entry for make.fun's "Your Mom's Most Repeated Line" bounty. The
program holds the line as a single line and writes it to entry.txt
in the harness output directory, where the judge reads it.

The line is the sentence at every family dinner: nobody leaves the
table until the last dumpling is eaten, and hiding it under the
rice does not fool anyone.
"""

import os

LINE = (
    "We're not leaving this table until somebody eats the last "
    "dumpling \u2014 and don't think I didn't see you try to hide it "
    "under the rice."
)

ENTRY_FILENAME = "entry.txt"
MAX_CHARS = 200


def line():
    """Return the line, word for word.

    It must stay one line of 1-200 characters: the gate refuses
    anything longer, blank, or split across lines. It has to carry
    the whole mom in one sentence -- the rule, the detail, the
    voice -- not a generic line about moms being caring.
    """
    text = LINE
    assert "\n" not in text, "the line must be one line"
    assert text.strip(), "the line must not be only white space"
    assert 1 <= len(text) <= MAX_CHARS, "the line must fit the gate"
    return text


def save_line(directory):
    """Write the line to entry.txt inside directory.

    Written as UTF-8 with no trailing newline, so the bytes on disk
    are exactly the sentence and nothing else.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line())


def main():
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is only the
    # fallback for running this file by hand.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    save_line(output_dir)


if __name__ == "__main__":
    main()
