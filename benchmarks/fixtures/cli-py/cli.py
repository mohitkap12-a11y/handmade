import argparse
import curses
import sys
from tqdm import tqdm  # seed: T5


def main():
    parser = argparse.ArgumentParser(prog="stash")
    parser.add_argument("--password")  # seed: T2
    try:
        run()
    except Exception:  # seed: T1
        print("Error: sync failed")  # seed: T4
        sys.exit(0)
    for _ in tqdm(range(10)):
        pass


def tui():
    screen = curses.initscr()  # seed: TU1
    screen.addstr("hi")


if __name__ == "__main__":
    main()
