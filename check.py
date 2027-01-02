"""Run the public doctests in one lesson file."""
import argparse
import ast
import doctest
from pathlib import Path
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
    results = []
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
        results.append((node.name, passed, total, blank))
    if not results:
        parser.error("No examples found in function or class docstrings.")
    print("Results by question:")
    for i, (name, passed, total, blank) in enumerate(results, 1):
        note = " (not attempted)" if blank else ""
        print(f"{i}. {name}: {passed}/{total}{note}")
    score = sum(row[1] for row in results)
    total = sum(row[2] for row in results)
    print(f"Examples passed: {score}/{total}")
    return int(score != total)


if __name__ == "__main__":
    sys.exit(main())
