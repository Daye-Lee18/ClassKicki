# ClassKicki · DATASCI 200

## What is in each lesson folder?

Open the current lesson in `exams/`. Some files have number prefixes to show the order.

| File | What to do |
|---|---|
| `student_lesson.md` | Read the Worked Examples and try the Quick Checks. |
| `practice.py` | Write Python code for the class problems. |
| `past_exam_practice.md` and `past_exam.py`, when provided | Read the past exam questions and write your code. |
| `homework.py` | Write Python code for the homework problems. |
| `check_practice.py` or `check_cases.py` | Run the examples to check your code. |

[Open E1](exams/e1/student_lesson.md) · [Open E2](exams/e2/1_student_lesson.md)

## What to do each week

1. **Before class** · Read the lesson and try the Quick Checks.
2. **In class** · Follow the Worked Examples, then write your own code for the class problems.
3. **After class** · Try the past exam practice if assigned. Finish the homework, run the homework check, and submit your code and any written answers requested.

## Check your code

Run the commands from the ClassKicki folder. On Windows, use `py` in place of `python3`.

| Check | E1 | E2 |
|---|---|---|
| Class problems | `python3 exams/e1/check_practice.py` | `python3 exams/e2/check_cases.py practice` |
| Past exam practice | `python3 -m doctest -v exams/e1/past_exam.py` | `python3 exams/e2/check_cases.py past` |
| Homework | `python3 exams/e1/check_practice.py --homework` | `python3 exams/e2/check_cases.py homework` |

With `check_cases.py`, add `q1` to check one question or `q1 --case 2` to check its second case.

## Add a test case

For a doctest, put a call and its expected result in the function's docstring (the text between triple quotes). Match the indentation of the existing examples.

```pycon
>>> at_least_two(
...     0, 5, 8
... )
True
```

Use `...` for each extra line of a call. Put the expected result immediately after the last line. Save the file and rerun the same check. The new example counts toward that question's total.

If the lesson uses `check_cases.py`, add the case under its question in `test_cases.py`. Each row gives a name, the arguments, and the expected result.

```python
("consecutive from 2", ([2, 3, 4],), True),
```

## Debug a failing case

Compare its input, expected output, and actual output. Pause at the line where the result first changes, inspect the variables, then rerun that case. Use `input.txt` when the exercise reads from a file. Compare the printed result with `expected_output.txt`.

- [VS Code debugger on Windows and macOS](exams/extra_vscode_debugger/1_student_lesson.md)
- [Debug input from a file](exams/extra_file_input_debugging/1_student_lesson.md)
