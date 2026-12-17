#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue (make.fun entry)."""
import os

ENTRY = """\
1. Off the heat instantly - don't stir or scrape. Stand the pot in a sink of shallow cold water to stop the scorching, then gently scoop only the pale top rice into a clean warm bowl, stopping well above the crust.
2. Lay a slice of plain white bread over the saved rice, cover the bowl for 5 minutes, then discard the bread: it absorbs the burnt smell without adding water that would turn the grains mushy.
3. Fluff once with a fork, never a spoon, and serve right away; gentle handling keeps the grains separate and leaves every charred bit behind in the pot.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
