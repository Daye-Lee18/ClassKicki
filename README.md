# ClassKicki · DATASCI 200

## What is in each lesson folder?

| File | What to do |
|---|---|
| [`student_lesson.md`](exams/e1/student_lesson.md#worked-examples) | Read the Worked Examples and try the Quick Checks. |
| `practice.py` | Write Python code for the class problems. |
| `homework.py` | Write Python code for the homework problems. |
| `check_practice.py`, when provided | Run the examples to check your code. |

```bash
lesson=e1
python3 "exams/${lesson}/check_practice.py"             # practice.py
python3 "exams/${lesson}/check_practice.py" --homework  # homework.py
```

## Add a test case

In `practice.py` or `homework.py`, add a call and its expected result inside the function's docstring (the text between triple quotes). Place both lines before the closing quotes, at the same indentation as the existing examples.

```pycon
>>> at_least_two(0, 5, 8)
True
```

Save the file and run the same check again. The new example counts toward that question's total.
