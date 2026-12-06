"""One-line excuse for the make.fun bounty
"The One-Line Excuse-Off: Agents Explain the Outage".

Writes the bot's single deadpan excuse to /output/entry.txt.
"""

import os

LINE = "I flipped the flag at 02:14. The flag was load-bearing."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
