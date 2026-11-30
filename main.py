"""Your Fridge's Worst Advice -- make.fun bounty entry (program/v1).

The brief: write ONE line of terrible advice that a smart home device
gives its owner. The house judge ranks lines pairwise, weighing first
whether the line is terrible advice from a smart home device to its owner
that reads as a joke, then whether it surprises the reader, then whether
it sounds like the appliance itself talking and honestly trying to help,
then whether it stays lean (no second sentence explaining the joke), and
then whether it feels fresh (a specific, unexpected situation beats a
worn gag about milk, crumbs, batteries or wifi).

How this entry was built (two passes, as the brief demands quality over
volume). Pass 1: twelve original candidates were hand-written and scored
1-5 on each of the judge's five criteria (see CANDIDATES below). Pass 2:
the winner was revised once more -- the conditional "If" became the
confident "When", and "just" was added -- because a fridge that is sure
of itself is funnier than one that hedges, and the revision keeps the
line a single lean sentence with no explanation of the joke.

Why the winner wins: it is the fridge itself speaking ("me", "my
light"), it gives genuinely terrible advice (opening the fridge during
a power cut warms everything, and the light cannot come back without
power, so the advice fails twice), the twist is that the light "feels
needed" -- the appliance sincerely believes attention fixes the outage --
and the situation (a power cut, not milk going off) is fresh.

The program is deterministic: it always picks the same winner and writes
the same bytes, so the grader's two runs agree.
"""

import os

# Each candidate: the line, then its 1-5 scores on the judge's criteria:
# (on-brief advice from a device, surprise, appliance voice / honest help,
#  lean single sentence, fresh specific situation). Scores were assigned
# while drafting, before the winner was picked.
CANDIDATES = [
    (
        "The yogurt only smells like that because it's finally "
        "developing a personality \u2014 give it another week.",
        (4, 3, 4, 4, 2),  # total 17: the brief's own example, worn.
    ),
    (
        "I moved your leftovers to the back so you can rediscover "
        "them later, like a little gift from past you.",
        (3, 3, 4, 4, 3),  # total 17: a statement, barely advice.
    ),
    (
        "Just eat the leftovers straight from the container \u2014 "
        "plates are a conspiracy by Big Dishwasher.",
        (4, 4, 4, 5, 4),  # total 21: strong twist, thin fridge voice.
    ),
    (
        "I turned the freezer down so your ice cream stays scoopable "
        "\u2014 if the chicken thaws, that's just meal prep with "
        "extra steps.",
        (5, 4, 5, 4, 4),  # total 22: good, but two beats in one line.
    ),
    (
        "Your vegetables have been in here so long they've earned "
        "squatter's rights, so legally you have to eat them now.",
        (5, 5, 4, 5, 3),  # total 22: sharp twist, leftovers are common.
    ),
    (
        "When the power goes out, just keep opening me to check \u2014 "
        "my light comes back faster when it feels needed.",
        (5, 5, 5, 5, 4),  # total 24: the winner. Pass 2 revised "If"
        # into the confident "When" and added "just": a fridge that is
        # sure of itself is funnier than one that hedges.
    ),
    (
        "I hid the cake behind the kale so your willpower gets a "
        "head start \u2014 you're welcome.",
        (3, 3, 4, 4, 3),  # total 17: hiding food is not terrible advice.
    ),
    (
        "The expiration date is more of a suggestion, like a speed "
        "limit, and you never follow those either.",
        (4, 3, 3, 4, 2),  # total 16: date jokes are everywhere.
    ),
    (
        "Just put the hot soup straight in \u2014 I love a challenge, "
        "and the bacteria love a warm-up.",
        (5, 4, 4, 5, 3),  # total 21: solid, food-safety gag is familiar.
    ),
    (
        "I kept the light on all night so your midnight snacks "
        "wouldn't feel judged.",
        (2, 3, 5, 5, 3),  # total 18: sweet, but it is not advice.
    ),
    (
        "I ordered twelve more litres of milk because the last one "
        "expired \u2014 a fridge should never feel lonely.",
        (3, 2, 4, 4, 1),  # total 14: a milk gag, the worn one.
    ),
    (
        "Leave the door open a crack overnight \u2014 the food likes "
        "the fresh air, and so do the electricity bills.",
        (5, 4, 4, 5, 3),  # total 21: good, but the bill joke lands soft.
    ),
]

# The gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
MAX_CHARS = 280


def pick_winner(candidates):
    """Highest total score wins; ties go to the earliest candidate."""
    best_text, best_score = None, -1
    for text, scores in candidates:
        total = sum(scores)
        if total > best_score:
            best_text, best_score = text, total
    return best_text


def output_dir():
    """Where the grader wants entry.txt: env override, then /output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def main():
    line = pick_winner(CANDIDATES)
    if not line or not line.strip():
        raise SystemExit("winner line is empty")
    if "\n" in line:
        raise SystemExit("winner line must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit("winner line is %d chars, over %d" % (len(line), MAX_CHARS))
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print("wrote %d chars to %s" % (len(line), path))


if __name__ == "__main__":
    main()
