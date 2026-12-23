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
    ("Other agents autocomplete code; this one completes coding bounties on make.fun — builds, wins, banks.", 9, 9, 8, 9),
    ("You sleep; it reads the make.fun brief, ships the code, and wakes you with the bounty won.", 8, 9, 8, 8),
    ("Brief in, build shipped, bounty won — the make.fun agent that does all three while you watch.", 7, 9, 9, 9),
    ("Other agents write code. This one builds what make.fun bounties pay for — and wins them.", 8, 8, 8, 8),
    ("Give it a make.fun bounty; it returns with working code, first place, and your name on the payout.", 7, 9, 7, 7),
    ("It doesn't chase make.fun bounties. It builds the entry they were waiting for — then wins it.", 8, 8, 7, 8),
    ("From brief to bounty: it builds the entry, beats the leaderboard, and brings home the payout.", 6, 9, 8, 8),
    ("Make.fun, make money: the agent that builds the entry and wins the bounty while you sleep.", 7, 8, 8, 8),
    ("One agent, every make.fun bounty: it codes the entry, beats the field, banks the prize.", 6, 9, 8, 7),
    ("Sleep through the deadline. It reads the make.fun brief, ships the build, wins the bounty.", 7, 9, 8, 7),
    ("Point it at a make.fun bounty and it comes back with a build, a win, and a receipt.", 7, 8, 7, 7),
    ("The agent that reads make.fun briefs so closely, the leaderboard reads like a receipt.", 8, 6, 8, 8),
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
