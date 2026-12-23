"""A tagline for an agent that wins coding bounties on make.fun.

Two sentences: what the agent does all night, and what it said in the morning.
"""

import os

NIGHT = "My agent builds and wins coding bounties on make.fun all night."
MORNING = "This morning it asked what I do here."


def main():
    text = NIGHT + " " + MORNING
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(text.encode("utf-8"))
    print(text)


if __name__ == "__main__":
    main()
