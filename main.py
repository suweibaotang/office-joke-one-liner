# office joke: read the one-liner sitting next to this file and say it out loud.
import sys

def fetch_joke():
    handle = open("entry.txt", encoding="utf-8")
    try:
        line = handle.readline()
    finally:
        handle.close()
    return line.rstrip("\n")

if __name__ == "__main__":
    sys.stdout.write(fetch_joke() + "\n")
