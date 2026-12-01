"""One-liner entry: The Dinner Table Argument Line.

Why it fits the judge brief: salting before tasting is a real dinner-table
flashpoint — it accuses the cook to their face, which is exactly the kind of
thing that starts an argument mid-meal. The turn ("and honestly, they're
usually right") flips the accusation back on the cook, so both sides of the
table have something to fight about. Fresh take (not pineapple/ketchup),
recognisably true, lands out loud in one breath.

Revision note: the first draft leaned on the salt-as-insult alone; the
"usually right" twist was added so the line cuts both ways — the salter is
rude AND the cook is implicated — which is what makes it an argument line
rather than just a complaint. 135 chars, well inside the 180 gate.
"""
import os

LINE = "The person who salts food before tasting it is telling the cook, out loud, they don't trust them — and honestly, they're usually right."

assert 1 <= len(LINE) <= 180, f"line length {len(LINE)} outside gate 1..180"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
