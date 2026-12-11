# First Day Advice for a Brand-New AI Agent
#
# Writes a single line to /output/entry.txt: advice for a brand-new AI
# agent on its first day at work.

import os

SENTENCE = (
    "Write down everything you assume on day one, then test the first "
    "assumption before lunch — your job is turning guesses into checks."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
