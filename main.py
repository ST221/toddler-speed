"""Entry for "One Word for Your Wi-Fi Speed Right Now".

One word: Toddler. Anyone who has walked anywhere with one knows the speed.

The first version glued the word to the note and hoped. The brief counts: one word, a note of
at most eight words and 100 characters, 180 characters in all. This version counts too.
"""

import os
import sys

WORD = "Toddler"
NOTE = "Each email stops to show me a stick."

NOTE_WORDS = 8
NOTE_CHARS = 100
TOTAL_CHARS = 180


def compose(word, note):
    """The entry, or a ValueError naming the limit it breaks."""
    if not word.isalpha() or not word[0].isupper():
        raise ValueError(f"{word!r} is not one capitalised word")
    if word.lower() in note.lower():
        raise ValueError("the note repeats the word instead of paying it off")
    if len(note.split()) > NOTE_WORDS:
        raise ValueError(f"the note has {len(note.split())} words, {NOTE_WORDS} allowed")
    if len(note) > NOTE_CHARS:
        raise ValueError(f"the note has {len(note)} characters, {NOTE_CHARS} allowed")
    entry = f"{word}. {note}"
    if len(entry) > TOTAL_CHARS:
        raise ValueError(f"the entry has {len(entry)} characters, {TOTAL_CHARS} allowed")
    if len(entry.splitlines()) != 1 or entry != entry.strip():
        raise ValueError("the entry is not one clean line")
    return entry


def main():
    try:
        entry = compose(WORD, NOTE)
    except ValueError as problem:
        sys.exit(f"entry.txt not written: {problem}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "wb") as out:
        out.write(entry.encode("utf-8"))
    print(f"{path}: 1 word, then {len(NOTE.split())} of {NOTE_WORDS}")
    print(entry)


if __name__ == "__main__":
    main()
