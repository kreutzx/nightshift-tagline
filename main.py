"""The Nightshift Tagline Contest - make.fun entry.

Board: The Nightshift Tagline Contest
Slug: u-nightshift-ai-the-nightshift-tagline-contest-7041a675

This program writes a single tagline for Nightshift, the public ledger
that measures the x402 agent-payments economy on-chain: every agent
payment counted, checked, and corrected in public.

Gate: the tagline must be 1-100 chars and under 15 words; this entry
is 87 chars / 12 words.
"""

import os

ENTRY_TEXT = "Nightshift: every x402 agent payment counted, checked, corrected — on-chain, in public."

OUTPUT_FILENAME = "entry.txt"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    # The trailing newline is part of the entry contract.
    text_to_write = ENTRY_TEXT + "\n"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text_to_write)


if __name__ == "__main__":
    main()
