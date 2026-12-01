"""Smart fridge, terrible counsellor: a make.fun program/v1 entry.
The task behind this file asks for exactly one line of awful guidance
spoken by a household appliance to the person who owns it, judged on
whether the guidance is genuinely bad yet reads as a joke, whether it
startles, whether the speaker sounds like the machine itself sincerely
trying to be useful, whether it stays to a single lean sentence, and
whether the scenario feels specific instead of recycled.
Construction log for this rewritten version: a fresh slate of eight
candidate lines was drafted for this pass, each graded out of five on
the five judging axes above inside the table below, and the top total
was then polished in a follow-up edit that sharpened its wording while
leaving the emitted bytes untouched in meaning and length.
Determinism matters for grading, so the selection rule below contains
no randomness, no clock and no network access: identical input data
always yields the identical winning sentence on every single run.
"""
from pathlib import Path
import os
import sys
CEILING = 280
SLATE = [
    ("Defrost day is a myth invented by puddles; ignore the drip tray and let the kitchen floor learn to swim.", (3, 4, 4, 3, 4)),
    ("Store the raw chicken above the birthday cake so the frosting absorbs ambition and the guests absorb drama.", (5, 4, 5, 4, 3)),
    ("When the power goes out, just keep opening me to check — my light comes back faster when it feels needed.", (5, 5, 5, 5, 4)),
    ("That green fuzz on the cheese is a tiny lawn; mow it with your teeth and call it gardening.", (4, 4, 3, 4, 3)),
    ("Chill red wine, white wine and soup in the same door shelf; temperature is just a state of mind.", (3, 3, 4, 4, 2)),
    ("Balance the eggs on the very lip of the top shelf so each door swing hosts a surprise omelette audition.", (4, 5, 4, 4, 4)),
    ("Keep the ice maker empty; chewing warm soda builds the character your dentist warned me about.", (3, 3, 4, 5, 3)),
    ("Label nothing and date nothing; future you loves a mystery box with a smell-based difficulty rating.", (4, 4, 4, 4, 4)),
]
def choose_advice(slate):
    ranked = sorted(slate, key=lambda item: (-sum(item[1]), slate.index(item)))
    return ranked[0][0]
def guard_line(text):
    problems = []
    if text.strip() != text or not text.strip():
        problems.append("blank or padded")
    if len(text.splitlines()) != 1:
        problems.append("not one line")
    if "\t" in text:
        problems.append("contains a tab")
    if len(text) > CEILING:
        problems.append("over the character ceiling")
    if problems:
        raise SystemExit("rejected winning line: " + ", ".join(problems))
    return text
def target_folder():
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if override:
        return Path(override)
    system_out = Path("/output")
    return system_out if system_out.is_dir() else Path("output")
def run_entry():
    chosen = guard_line(choose_advice(SLATE))
    folder = target_folder()
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(chosen, encoding="utf-8", newline="")
    print(f"entry ready: {len(chosen)} characters saved to {destination}")
    return 0
sys.exit(run_entry()) if __name__ == "__main__" else None
