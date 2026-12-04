# Entry point for the office-joke one-liner.
# The checker may start this script from any working directory, so the
# joke file is found through this script's own location, never via the cwd.

import os


def fetch_joke():
    home = os.path.dirname(__file__)
    note = os.path.join(home, "entry.txt")
    with open(note, encoding="utf-8") as handle:
        return handle.read().strip()


if __name__ == "__main__":
    print(fetch_joke())
