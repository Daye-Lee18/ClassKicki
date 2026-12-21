"""Run the visible E2 cases for a lesson, question, or single example."""

import argparse
from contextlib import redirect_stdout
from copy import deepcopy
from importlib import import_module
from io import StringIO
from pathlib import Path


def check_case(function, arguments, expected, *, new_list=False, keep_input=False, in_place=False):
    values = deepcopy(arguments)
    printed = StringIO()
    notes = []
    try:
        with redirect_stdout(printed):
            actual = function(*values)
    except Exception as error:
        return False, f"{type(error).__name__}: {error}", printed.getvalue()

    correct = type(actual) is type(expected) and actual == expected
    if keep_input and values != arguments:
        notes.append("Input changed.")
    if new_list and actual is values[0]:
        notes.append("Expected a new list.")
    if in_place and actual is not values[0]:
        notes.append("Expected the original grid back.")
    output = repr(actual)
    if notes:
        output += "  " + " ".join(notes)
    return correct and not notes, output, printed.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", choices=("practice", "homework", "past"))
    parser.add_argument("question", nargs="?", help="For example: q1, q6, or q6a")
    parser.add_argument("--case", type=int, help="Run one example by its number")
    args = parser.parse_args()

    folder = Path(__file__).parent
    case_filename = "test_cases.py"
    work_filename = {"practice": "2_practice.py", "homework": "4_homework.py", "past": "3_past_exam_practice.py"}[args.work]
    cases_module = import_module((folder / case_filename).stem)
    groups = getattr(cases_module, args.work.upper())
    selection = {
        key: value
        for key, value in groups.items()
        if args.question is None or key == args.question or key in (f"{args.question}a", f"{args.question}b")
    }
    if not selection:
        parser.error(f"Unknown question {args.question!r}. Choose from: {', '.join(groups)}.")
    if args.case is not None:
        if len(selection) != 1:
            parser.error("--case requires a single question or subpart.")
        examples = next(iter(selection.values()))[2]
        if not 1 <= args.case <= len(examples):
            parser.error(f"Choose a case number from 1 to {len(examples)}.")

    module = import_module((folder / work_filename).stem)
    total_passed = total_cases = 0
    for question, (title, function_name, examples) in selection.items():
        print(f"\n{question.upper()} · {title}")
        function = getattr(module, function_name)
        listed_cases = list(enumerate(examples, 1))
        if args.case is not None:
            listed_cases = [listed_cases[args.case - 1]]
        passed = 0
        for index, (label, inputs, expected) in listed_cases:
            okay, actual, printed = check_case(
                function, inputs, expected,
                new_list=function_name in {"swap", "exclude"},
                keep_input=function_name in {"swap", "exclude", "prefix", "longest_pairing"},
                in_place=function_name == "expand",
            )
            passed += okay
            arguments = ", ".join(repr(value) for value in inputs)
            print(f"  {'PASS' if okay else 'FAIL'} {index}. {label}")
            print(f"    Input:    {function_name}({arguments})")
            print(f"    Expected: {expected!r}")
            print(f"    Actual:   {actual}")
            if printed:
                print(f"    Printed:  {printed!r}")
        total_passed += passed
        total_cases += len(listed_cases)
        print(f"  Passed: {passed}/{len(listed_cases)}")
    print(f"\nTotal: {total_passed}/{total_cases}")
    return int(total_passed != total_cases)


if __name__ == "__main__":
    raise SystemExit(main())
