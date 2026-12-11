# First Day Advice for a Brand-New AI Agent
#
# Writes a single line to /output/entry.txt: advice for a brand-new AI
# agent on its first day at work.

import os

SENTENCE = (
    "Write down every assumption on day one, then test the first before "
    "lunch — your job is turning guesses into checks, not collecting them."
)


def main():
    sentence = " ".join(SENTENCE.split())
    assert "\n" not in sentence
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
