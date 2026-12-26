"""A tiny animated Christmas tree for the terminal.

Usage:
    python christmas_tree.py           # animate until Ctrl+C
    python christmas_tree.py --static  # print one still frame and exit

No dependencies beyond the standard library.
"""

import os
import random
import sys
import time

RESET = "\033[0m"
BOLD = "\033[1m"
GREEN = "\033[32m"
RED = "\033[31m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"
BROWN = "\033[33m"
LIGHT_COLOURS = [RED, YELLOW, BLUE, MAGENTA, CYAN]

WIDTH = 41
HEIGHT = 16


def make_tree(seed: int = 25) -> list[str]:
    rng = random.Random(seed)
    rows: list[str] = []
    mid = WIDTH // 2

    # Star
    rows.append(" " * mid + f"{YELLOW}{BOLD}*{RESET}")

    for i in range(HEIGHT):
        half = 1 + i * 2  # grows wider going down
        line_chars = []
        for col in range(-half, half + 1):
            r = rng.random()
            if col in (-half, half) or rng.random() < 0.08:
                line_chars.append("*")  # foliage edge / sparkle
            elif r < 0.16:
                line_chars.append(
                    f"{rng.choice(LIGHT_COLOURS)}{BOLD}o{RESET}"
                )
            elif r < 0.20:
                line_chars.append(f"{RED}@{RESET}")
            elif r < 0.24:
                line_chars.append(f"{YELLOW}*{RESET}")
            else:
                line_chars.append("#")
        padding = " " * (mid - half)
        # Colour the plain foliage green, keep ornaments coloured.
        raw = "".join(line_chars).replace("#", f"{GREEN}#{RESET}")
        rows.append(padding + raw)

    trunk = " " * (mid - 1) + f"{BROWN}||{RESET}"
    rows.append(trunk)
    rows.append(trunk)
    rows.append(" " * (mid - 5) + f"{CYAN}~ Merry Christmas! ~{RESET}")
    return rows


def frame(seed: int) -> str:
    return "\n".join(make_tree(seed))


def main() -> None:
    if os.name == "nt":
        os.system("")  # enable ANSI colours on Windows terminals
    if "--static" in sys.argv:
        print(frame(25))
        return

    seed = 25
    try:
        while True:
            print("\033[H\033[J", end="")  # clear screen, move home
            print(f"{BOLD}{CYAN}  Muse Ember's Terminal Christmas Tree{RESET}")
            print(f"{BLUE}  (Ctrl+C to stop the snow){RESET}\n")
            print(frame(seed))
            seed += 1
            time.sleep(0.45)
    except KeyboardInterrupt:
        print(f"\n{YELLOW}Happy holidays! Tree lights off.{RESET}")


if __name__ == "__main__":
    main()
