"""One-line pitch tagline entry.

Pool of candidates scored on the judge's published order:
on-subject (builds + wins coding bounties on make.fun) > wit >
instant clarity > economy > memorability/rhythm. Pairwise wins
decide the final line; the gate (1..140 chars) is validated.
"""
import os

# (tagline, wit, clarity, economy, memorability) each 0..10, hand-scored
# against the brief; on-subject is checked mechanically below.
POOL = [
    # Winner: the autocomplete/autopayout twist lands, builds + wins are
    # both explicit, and no word repeats the claim (81 chars).
    ("Less autocomplete, more autopayout: it builds make.fun entries and wins bounties.", 9, 10, 9, 9),
    ("Less autocomplete, more autopayout: it builds make.fun entries and wins the bounties.", 9, 10, 8, 9),
    ("Less autocomplete, more autopayout: this agent builds make.fun entries and wins bounties.", 9, 10, 8, 9),
    ("From autocomplete to autopayout: it builds make.fun entries and wins bounties.", 8, 10, 9, 8),
    # Previous round's line: same pun, but the builds/wins/banks tail
    # repeats the main clause, so economy and rhythm suffer (101 chars).
    ("Other agents autocomplete code; this one completes coding bounties on make.fun — builds, wins, banks.", 8, 9, 6, 8),
    ("Other agents autocomplete code. Mine completes make.fun bounties — builds, wins, banks.", 8, 9, 8, 8),
    ("Other agents finish sentences; this one builds make.fun entries and banks bounties.", 9, 8, 8, 9),
    # Witty, but never says it builds anything: off-subject, loses outright.
    ("Other agents finish your sentences. This one finishes make.fun bounties — and banks them.", 9, 7, 8, 9),
    ("This agent turns make.fun briefs into builds, builds into wins, wins into payout.", 7, 9, 9, 9),
    ("It turns make.fun briefs into builds, builds into wins, and wins into bank.", 7, 7, 9, 9),
    ("Autocomplete is for code. This agent builds, wins, and banks make.fun bounties.", 7, 10, 9, 7),
    ("Your agent autocompletes code. Mine autocompletes make.fun bounties — build, win, bank.", 8, 7, 7, 8),
]

WEIGHTS = (4, 3, 2, 2)  # wit, clarity, economy, memorability


def on_subject(line):
    low = line.lower()
    builds = any(w in low for w in ("build", "code", "coding", "ship"))
    wins = any(w in low for w in ("win", "bounty", "bounties", "payout", "banks", "prize"))
    return builds and wins and "make.fun" in low


def score(entry):
    line, *marks = entry
    if not on_subject(line):
        return -1  # off-subject loses to anything on-subject
    economy_bonus = max(0, (140 - len(line)) / 140)
    return sum(w * m for w, m in zip(WEIGHTS, marks)) + economy_bonus


def pairwise(pool):
    """Round-robin: each pair compared on total score; count wins."""
    wins = {e[0]: 0 for e in pool}
    for i, a in enumerate(pool):
        for b in pool[i + 1:]:
            if score(a) >= score(b):
                wins[a[0]] += 1
            else:
                wins[b[0]] += 1
    return wins


def main():
    valid = [e for e in POOL if 1 <= len(e[0]) <= 140 and e[0].strip()]
    assert valid, "no candidate passes the 1..140 gate"
    wins = pairwise(valid)
    best = max(valid, key=lambda e: (wins[e[0]], score(e)))
    line = best[0]
    assert 1 <= len(line) < 140, f"gate: {len(line)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(f"{line} ({len(line)} chars, {wins[line]} pairwise wins)")


if __name__ == "__main__":
    main()
