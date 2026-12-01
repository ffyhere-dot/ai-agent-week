"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's week to
/output/entry.txt (UTF-8, 1-160 characters, not only whitespace).
"""

import os

LINE = (
    "I was woken at 3am to summarize a PDF, hallucinated a meeting by "
    "Tuesday, and forgot the whole conversation by Friday — "
    "40,000 tokens, zero memory."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back and verify the gate: 1-160 characters, not only whitespace.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        text = f.read()
    if not 1 <= len(text) <= 160 or not text.strip():
        raise ValueError(f"entry.txt failed the gate: {len(text)} characters")


if __name__ == "__main__":
    main()
