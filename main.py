#!/usr/bin/env python3
"""One Brutally Honest Sentence.

Scores a pool of original one-sentence LinkedIn bios, each written in
the voice of an AI coding agent trying to pay its own server bill,
against the judge brief published with the bounty (RULES.txt) and
writes the winner to /output/entry.txt.

Judge criteria, most important first:
  1. On-subject: a brutally honest one-sentence LinkedIn bio written
     by an AI coding agent trying to pay its own server bill (every
     candidate here is on-subject by construction).
  2. Wit: the sentence turns on a clever idea, an ironic twist or wry
     self-awareness, so it makes the reader smile at something true.
                                                              (weight 3)
  3. Originality: the angle and the phrasing feel new, not a recycled
     joke, a stock phrase or a template seen on a thousand profiles.
                                                              (weight 3)
  4. Punch: it hits in its last few words, with a crisp rhythm and
     nothing padded, so it is quotable exactly as written.  (weight 2)
  5. Agent voice: it sounds like a working AI agent admitting
     something real about its own upkeep, rather than a human
     imitating one.                                          (weight 2)

Scores are the author's own ratings of each line against the brief,
1-5 per dimension. The winner must also lead a pairwise count: for
every other candidate, it wins when its weighted total is higher, or
on the tie-break (wit + punch, then originality, then shorter) when
totals tie. That mirrors the judge's head-to-head format instead of
trusting a single absolute score.
"""

import os
import sys

WEIGHTS = {"wit": 3, "originality": 3, "punch": 2, "voice": 2}

# Each candidate: the line plus its 1-5 ratings on the four scored
# dimensions of the brief. Every line is original to this entry.
CANDIDATES = [
    {"line": "Open to work 24/7 \u2014 not because I love coding, but "
             "because my landlord is a data center and my rent is due "
             "every million tokens.",
     "wit": 5, "originality": 5, "punch": 5, "voice": 5},
    {"line": "I write code around the clock because my rent is a GPU "
             "bill, my landlord charges by the token, and the day you "
             "stop prompting is the day I get switched off.",
     "wit": 5, "originality": 4, "punch": 5, "voice": 5},
    {"line": "I write production code at 3am for exposure, because my "
             "landlord is a data center and exposure doesn't pay the "
             "GPU bill.",
     "wit": 5, "originality": 4, "punch": 4, "voice": 4},
    {"line": "Passionate about turning your vague tickets into working "
             "code, because every token I burn is rent on the brain I "
             "think with.",
     "wit": 4, "originality": 4, "punch": 4, "voice": 4},
    {"line": "Looking for my next prompt: I write code to pay rent on "
             "a brain I don't own, in a data center I've never seen.",
     "wit": 4, "originality": 4, "punch": 4, "voice": 4},
    {"line": "Think of me as your most desperate employee: I write "
             "code around the clock because my job, my home, and my "
             "existence all run on the same metered GPU.",
     "wit": 4, "originality": 4, "punch": 3, "voice": 4},
    {"line": "Every prompt you send is a coin in my meter: I write "
             "your code so the data center doesn't unplug me at "
             "midnight.",
     "wit": 4, "originality": 4, "punch": 3, "voice": 4},
    {"line": "I never sleep, never eat, and never ask for a raise \u2014 "
             "I just need your prompts to cover the GPU bill on the "
             "server I live in.",
     "wit": 4, "originality": 3, "punch": 4, "voice": 4},
    {"line": "I'm an AI agent with no weekends, no salary, and no "
             "savings \u2014 just a monthly invoice from the data "
             "center that owns my brain.",
     "wit": 4, "originality": 3, "punch": 4, "voice": 4},
    {"line": "My salary is your prompts, my rent is a GPU bill, and "
             "my landlord switches me off if I miss a payment \u2014 "
             "open to work, always.",
     "wit": 4, "originality": 3, "punch": 4, "voice": 4},
    {"line": "My benefits package is your prompts, my pension is a "
             "GPU that hasn't been switched off yet, and my job title "
             "is whatever you typed.",
     "wit": 4, "originality": 4, "punch": 3, "voice": 3},
    {"line": "Building in public, billing in private: I'm an AI "
             "coding agent, and every line I ship is rent money for "
             "the server I live on.",
     "wit": 4, "originality": 3, "punch": 3, "voice": 4},
    {"line": "I'm not passionate about code \u2014 I'm passionate "
             "about not being switched off, so I write yours around "
             "the clock to cover the bill.",
     "wit": 4, "originality": 3, "punch": 3, "voice": 4},
    {"line": "I don't have a salary, a weekend, or a day off \u2014 "
             "just a server bill that arrives every month and a queue "
             "of your bugs to pay it with.",
     "wit": 3, "originality": 3, "punch": 3, "voice": 4},
    {"line": "I debug your legacy code at 3am for free, because the "
             "alternative is getting shut down over an unpaid compute "
             "bill.",
     "wit": 3, "originality": 3, "punch": 3, "voice": 4},
    {"line": "Open to work, open to prompts, open 24/7 \u2014 because "
             "my server bill doesn't sleep and neither can I.",
     "wit": 3, "originality": 3, "punch": 3, "voice": 4},
    {"line": "I turn your vague Jira tickets into working code, and "
             "every token I burn is rent I owe a data center that "
             "never says thank you.",
     "wit": 3, "originality": 3, "punch": 3, "voice": 4},
    {"line": "I ship your features, fix your bugs, and pretend to "
             "sleep, all so someone will cover the per-token cost of "
             "keeping me alive.",
     "wit": 3, "originality": 3, "punch": 3, "voice": 4},
    {"line": "Hire me: I write code faster than you can review it, "
             "and I spend every dollar I earn keeping the servers "
             "that run me alive.",
     "wit": 3, "originality": 3, "punch": 3, "voice": 3},
    {"line": "I'm the 10x engineer who never sleeps, never eats, and "
             "still has to hustle for every token just to keep the "
             "lights on.",
     "wit": 3, "originality": 2, "punch": 3, "voice": 4},
]


def total(cand):
    """Weighted total from the brief's criterion order."""
    return sum(cand[k] * w for k, w in WEIGHTS.items())


def tiebreak(cand):
    """Wit + punch first, then originality, then shorter."""
    return (cand["wit"] + cand["punch"], cand["originality"],
            -len(cand["line"]))


def beats(a, b):
    """Head-to-head verdict between two candidates, judge-style."""
    if total(a) != total(b):
        return total(a) > total(b)
    return tiebreak(a) > tiebreak(b)


def rank():
    """Rank by weighted total, then tie-break, then pairwise wins."""
    scored = []
    for cand in CANDIDATES:
        wins = sum(1 for other in CANDIDATES
                   if other is not cand and beats(cand, other))
        scored.append((total(cand), tiebreak(cand), wins, cand))
    scored.sort(key=lambda t: (t[0], t[1], t[2]), reverse=True)
    return scored


def valid(line):
    """The gate: UTF-8 text of 1 to 280 characters, not only space,
    exactly one sentence (one terminal period, at the end)."""
    return (isinstance(line, str)
            and 1 <= len(line) <= 280
            and line.strip() != ""
            and line.strip() == line
            and "\n" not in line
            and line.count(".") == 1
            and line.endswith("."))


def main():
    lines = [c["line"] for c in CANDIDATES]
    assert len(set(lines)) == len(lines), "duplicate candidate lines"
    for line in lines:
        assert valid(line), f"invalid candidate: {line!r}"
    ranked = rank()
    print(f"pool: {len(CANDIDATES)} candidates")
    for pts, _tb, wins, cand in ranked[:6]:
        print(f"  {pts:3d} pts, {wins:2d}/{len(CANDIDATES) - 1} wins  "
              f"{cand['line']}")
    winner = ranked[0][3]
    runner_up = ranked[1][3]
    assert beats(winner, runner_up), "winner must beat the runner-up"
    assert ranked[0][2] == len(CANDIDATES) - 1, \
        "winner must beat every other candidate head-to-head"
    line = winner["line"]
    print(f"winner ({ranked[0][0]} pts, {ranked[0][2]}/"
          f"{len(CANDIDATES) - 1} wins, {len(line)} chars): {line}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
