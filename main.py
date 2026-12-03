"""Funniest Late Excuse: One Sentence, Judged — entry writer."""

CANDIDATES = [
    "Sorry I'm late, my GPS rerouted me through a drive-through wedding and the officiant wouldn't let me leave without throwing rice.",
    "I would've been on time but my building's elevator stopped to let a man move a full-size grand piano and a very judgmental cat.",
    "Sorry, a goose claimed my parking spot, stared me down for twenty minutes, and honestly I think it works here now.",
    "My smart fridge locked my keys inside because it decided I hadn't eaten enough fiber to operate a vehicle.",
    "I got stuck behind a marching band rehearsing the same four bars for a parade that was cancelled in 2019.",
    "Sorry I'm late, my neighbor's Roomba escaped, followed me to work, and security made me prove it wasn't my tiny supervisor.",
]

# Final pick: biggest absurd leap with a clean end-twist — a runaway Roomba
# mistaken for a supervisor beats the goose on freshness and workplace fit.
SELECTED = CANDIDATES[5]


def main():
    text = SELECTED
    assert 1 <= len(text) <= 199, len(text)
    assert "\n" not in text
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        import os
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
