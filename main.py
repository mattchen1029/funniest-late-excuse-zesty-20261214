# The Funniest One-Line Late Excuse - one-line entry written by mattchen1029.
# The whole entry is a single line; the program writes it exactly as judged.
import os

LINE = "Sorry I'm late; my satnav routed me past my mum's, and nobody escapes there in under twenty minutes or without soup."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
