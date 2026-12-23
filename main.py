"""A tagline for an agent that wins coding bounties on make.fun.

Two sentences: the pitch (what the agent does, and where), then the turn (what
it said in the morning). The pitch must carry every fact by itself, because the
turn is only a joke; the program refuses to write a line that forgets one.
"""

import os
import sys

LIMIT = 140
FACTS = ("agent", "builds", "wins", "coding bounties", "make.fun")

PITCH = "My agent builds and wins coding bounties on make.fun all night."
TURN = "This morning it asked what I do here."


def tagline(pitch, turn):
    missing = [fact for fact in FACTS if fact not in pitch]
    if missing:
        sys.exit("the pitch does not say: " + ", ".join(missing))
    if len(turn) >= len(pitch):
        sys.exit("the turn has to be shorter than the pitch")
    line = f"{pitch} {turn}"
    if len(line) > LIMIT or not line.isprintable():
        sys.exit(f"{len(line)} characters; one plain line of {LIMIT} fits")
    return line


def main():
    line = tagline(PITCH, TURN)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(line.encode("utf-8"))
    print(line)


if __name__ == "__main__":
    main()
