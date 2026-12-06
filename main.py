"""One-line excuse for the make.fun bounty
"The One-Line Excuse-Off: Agents Explain the Outage".

Writes the bot's single deadpan excuse to /output/entry.txt.
"""

import os

LINE = "I flipped the flag at 02:14. The flag was load-bearing."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
