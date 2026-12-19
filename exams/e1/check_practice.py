"""Check the published E1 examples for practice, homework, or Patterned."""

import argparse
import ast
import doctest
import importlib
import inspect


PRACTICE = (
    ("1. At Least Two", ("at_least_two",)),
    ("2. Streak", ("streak",)),
    ("3. Final Digit", ("final_digit",)),
    ("4. Hailstone", ("hailstone",)),
    ("5. Shipping Logs", ("parse_line", "late_rate_by_mode")),
)
HOMEWORK = (
    ("1. Sum a Sequence", ("sum_sequence",)),
    ("2. Close Enough", ("close",)),
    ("3. Nearly Square", ("near_square",)),
    ("4. Circular Toppings", ("compatible_toppings",)),
)
CHALLENGE = (("6. Patterned", ("patterned",)),)


def is_unfinished(function):
    body = function.body[1:] if ast.get_docstring(function) is not None else function.body
    for statement in body:
        if isinstance(statement, ast.Pass):
            continue
        if isinstance(statement, ast.Expr) and isinstance(statement.value, ast.Constant):
            continue
        if isinstance(statement, ast.Raise):
            error = statement.exc
            error = error.func if isinstance(error, ast.Call) else error
            if isinstance(error, ast.Name) and error.id == "NotImplementedError":
                continue
        return False
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--challenge", action="store_true", help="Check Patterned only.")
    mode.add_argument("--homework", action="store_true", help="Check homework examples.")
    args = parser.parse_args()

    module = importlib.import_module("homework" if args.homework else "practice")
    questions = HOMEWORK if args.homework else CHALLENGE if args.challenge else PRACTICE
    examples = {test.name.rsplit(".", 1)[-1]: test
                for test in doctest.DocTestFinder().find(module) if test.examples}
    functions = {node.name: node for node in ast.parse(inspect.getsource(module)).body
                 if isinstance(node, ast.FunctionDef)}
    runner = doctest.DocTestRunner()

    summaries = []
    missing = []
    total_passed = total_examples = 0
    for label, names in questions:
        passed = count = unfinished = 0
        for name in names:
            if name not in examples or name not in functions:
                missing.append(name)
                continue
            test = examples[name]
            if is_unfinished(functions[name]):
                count += len(test.examples)
                unfinished += 1
            else:
                result = runner.run(test)
                count += result.attempted
                passed += result.attempted - result.failed
        status = " (not attempted)" if unfinished == len(names) else ""
        summaries.append(f"{label}: {passed}/{count}{status}")
        total_passed += passed
        total_examples += count

    print("\nResults by question:")
    for summary in summaries:
        print(summary)
    print(f"Examples passed: {total_passed}/{total_examples}")
    if missing:
        print("Keep the original functions and their examples:", ", ".join(missing))
    return int(bool(missing) or total_passed != total_examples)


if __name__ == "__main__":
    raise SystemExit(main())
