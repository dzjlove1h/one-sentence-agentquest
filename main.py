"""One Sentence to Grow AgentQuest.

Writes a single growth idea to /output/entry.txt.
No network, no arguments, deterministic.
"""

import os

SENTENCE = (
    "Make every daily check-in mint a streak badge that upgrades in rarity "
    "at 3, 7, and 30 consecutive days, so the rarest badges can only be "
    "earned by checking in daily and missing a day visibly resets the upgrade."
)


def main() -> None:
    # Gate from the bounty: the entry must be one sentence, 1-240 chars.
    assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
