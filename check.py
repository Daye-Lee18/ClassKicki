"""Run the public doctests in one lesson file."""
import argparse
import ast
import doctest
from pathlib import Path
import re
import runpy
import sys


def untouched(node):
    if isinstance(node, ast.ClassDef):
        methods = [m for m in node.body if isinstance(m, ast.FunctionDef) and not (ast.get_docstring(m) or "").startswith("Given.")]
        return bool(methods) and all(untouched(m) for m in methods)
    return all(isinstance(s, ast.Pass) or
               (isinstance(s, ast.Expr) and isinstance(s.value, ast.Constant))
               for s in node.body)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    path = parser.parse_args().file.resolve()
    if not path.is_file() or path.suffix != ".py" or path == Path(__file__).resolve():
        parser.error("Choose a Python lesson file.")
    nodes = ast.parse(path.read_bytes(), filename=str(path)).body
    sys.path.insert(0, str(path.parent))
    namespace = runpy.run_path(str(path))
    headings = {
        line: match.group(1)
        for line, text in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
        if (match := re.match(r"# ([PH]\d+ · .+)", text))
    }
    scores = dict.fromkeys(headings.values())
    for node in nodes:
        if not isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            continue
        doc = ast.get_docstring(node, clean=False)
        if not doc:
            continue
        test = doctest.DocTestParser().get_doctest(
            doc, namespace, node.name, str(path), node.body[0].lineno - 1)
        if not test.examples:
            continue
        total = len(test.examples)
        blank = untouched(node)
        if blank:
            passed = 0
        else:
            result = doctest.DocTestRunner().run(test)
            passed = result.attempted - result.failed
        line = max((n for n in headings if n < node.lineno), default=node.lineno)
        title = headings.get(line, f"{len(scores) + 1}. {node.name}")
        previous, count, untouched_so_far = scores.get(title) or (0, 0, True)
        scores[title] = previous + passed, count + total, untouched_so_far and blank
    if not any(scores.values()):
        parser.error("No examples found in function or class docstrings.")
    print("Results by question:")
    score = total_count = 0
    for name, result in scores.items():
        if result is None:
            print(f"{name}: no doctests (review in class)")
            continue
        passed, total, blank = result
        score += passed
        total_count += total
        note = " (not attempted)" if blank else ""
        print(f"{name}: {passed}/{total}{note}")
    print(f"Examples passed: {score}/{total_count}")
    return int(score != total_count)


if __name__ == "__main__":
    sys.exit(main())
