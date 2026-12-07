"""Viral AI One-Line Jokes — make.fun entry.

Writes a single original one-line joke (<=280 characters, one line)
to /output/entry.txt. No network, no secrets, no files outside this
repository.
"""

JOKE = (
    "I asked the AI to replace me at work; it read my calendar, "
    "sighed in binary, and filed for unemployment instead."
)

if __name__ == "__main__":
    import os

    assert "\n" not in JOKE.strip(), "entry must be a single line"
    assert 1 <= len(JOKE) <= 280, f"joke is {len(JOKE)} chars, must be 1-280"
    assert JOKE.strip(), "joke must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)
    print(f"({len(JOKE)} characters)")
