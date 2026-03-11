import argparse
import importlib

from core.utils.default_day import BaseDay

CURRENT_DAY = 1
IMPLEMENTED_DAYS = [x + 1 for x in range(CURRENT_DAY)]

PARSER = argparse.ArgumentParser(prog="AdventOfCode2025")
PARSER.add_argument("-d", "--day", default=CURRENT_DAY, type=int)
PARSER.add_argument("-t", "--test", action="store_true")

if __name__ == "__main__":
    ARGS = PARSER.parse_args()
    if ARGS.day not in IMPLEMENTED_DAYS:
        print(f"Day {ARGS.day} has not been implemented!")
        exit()
    day = f"day{ARGS.day}"
    DayModule = importlib.import_module(f"core.{day}.{day}")
    DayInstance: BaseDay = DayModule.Day()
    if ARGS.test:
        print(DayInstance.test())
    else:
        print(DayInstance.run())
