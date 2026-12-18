"""Check the published E1 examples for practice, homework, or Patterned."""

import argparse
import doctest
import importlib


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--challenge", action="store_true", help="Check Patterned only.")
    mode.add_argument("--homework", action="store_true", help="Check homework examples.")
    args = parser.parse_args()

    module = importlib.import_module("homework" if args.homework else "practice")
    finder = doctest.DocTestFinder()
    runner = doctest.DocTestRunner()
    for test in finder.find(module):
        if args.homework or (test.name == "practice.patterned") == args.challenge:
            runner.run(test)
    result = runner.summarize()
    if not result.attempted:
        print("No examples found. Check that the examples are still in your file.")
        return 1
    print(f"Examples passed: {result.attempted - result.failed}/{result.attempted}")
    return int(result.failed > 0)


if __name__ == "__main__":
    raise SystemExit(main())
