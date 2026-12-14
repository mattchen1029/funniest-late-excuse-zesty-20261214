# The Funniest One-Line Late Excuse - one-line entry written by mattchen1029.
# The whole entry is a single line; the program writes it exactly as judged.
# Structure: LINE constant (the judged text, <=160 chars, one sentence),
# then main() validates the constraints and writes it verbatim to /output.
import os

LINE = "Sorry I'm late; my satnav routed me past my mum's, and nobody escapes there in under twenty minutes or without soup."


def main():
    """Write the late excuse, guarding the 160-character gate."""
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.count(".") == 1 and LINE.endswith(".")
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE == LINE.strip(), "no leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
