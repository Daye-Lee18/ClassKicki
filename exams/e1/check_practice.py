"""Check the required E1 examples, or the optional challenge on its own."""

import argparse
import doctest

import practice


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--challenge", action="store_true", help="Check Patterned only.")
    args = parser.parse_args()

    finder = doctest.DocTestFinder()
    runner = doctest.DocTestRunner()
    for test in finder.find(practice):
        is_challenge = test.name == "practice.patterned"
        if is_challenge == args.challenge:
            runner.run(test)
    result = runner.summarize()
    if not result.failed:
        print(f"All {result.attempted} selected examples passed.")
    return int(result.failed > 0)


if __name__ == "__main__":
    raise SystemExit(main())
