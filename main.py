"""Entry point: echo the single sentence kept in entry.txt."""

import os


def load_sentence():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as handle:
        return handle.read().strip()


if __name__ == "__main__":
    print(load_sentence())
