"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
/output/entry.txt. The line targets the hallucinated-API failure mode:
agents inventing functions that do not exist.

Deterministic: the output is a constant string, identical on every run.
"""

import os

SENTENCE = (
    "Never call a function you have not seen in the repo or the library "
    "docs; if it does not exist, say so instead of inventing it."
)


def verify_written() -> None:
    """Read the entry back and check it against the gate.

    The gate requires UTF-8 text of 1 to 200 characters, not only
    whitespace. A mismatch here means the program wrote something
    other than the sentence it was built to write.
    """
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == SENTENCE, "entry.txt does not match the sentence"
    assert 1 <= len(written) <= 200, "entry.txt is outside 1-200 chars"
    assert written.strip(), "entry.txt is only whitespace"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    verify_written()


if __name__ == "__main__":
    main()
