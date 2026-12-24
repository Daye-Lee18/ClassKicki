# E1 · Functions, loops, and strings

Read the examples first. Then solve the class problems in [`practice.py`](practice.py). The examples inside each function show its expected input and output.

<details>
<summary>Extra Reading</summary>

- [Basic-Computing Chapter 4 · Conditionals](https://haesunbyun.github.io/Basic-Computing-Ver.2/BB_chapter4.html)
- [Basic-Computing Chapter 5 · Loops](https://haesunbyun.github.io/Basic-Computing-Ver.2/BB_chapter5.html)
- [mybook Chapter 8 · Functions](https://daye-lee18.github.io/mybook/_pages/basics/8_functions.html)

</details>

## Quick reference

| Concept | What to remember |
|---|---|
| **Function** (named code you can call) | A **parameter** is a name in the definition. An **argument** is a value passed in. `return` sends a value back and ends the call. `print()` displays a value. |
| **Branch** (one path chosen by a condition) | In an `if` / `elif` / `else` chain, Python runs the first matching branch. Try a value exactly at the cutoff. |
| **Loop** (code that repeats) | Use `for` to visit items. Use `while` to repeat while a condition holds. Identify the value that changes and what makes the loop stop. |
| **Running count** and **running total** | A count adds one per match. A total adds the value itself. |
| **Digits** | For a nonnegative integer `n`, `n % 10` gives the last digit. `n // 10` removes it. |
| **Truthy** and **falsy** | A condition treats `7` and `[1]` as true. It treats `0`, `[]`, and `None` as false. `bool()` returns the Boolean `True` or `False`. |
| **Text record** (one line with several fields) | `.split()` separates fields. `.strip()` removes outer spaces. A **dictionary** stores one value per key, such as a count per shipping mode. |

## Worked Examples

### 1. Trace a branch

Predict the result for each input. Check which branch runs first.

```python
def delivery_label(days):
    if days <= 1:
        return "express"
    elif days <= 3:
        return "standard"
    return "late"

for days in [1, 3, 4]:
    print(delivery_label(days))
```

**Quick check.** What changes if you replace `return "standard"` with `print("standard")`?

```text
My prediction:

My answer and notes:

```

### 2. Trace a loop

Write down the value of `n` after each pass. Then run the code.

```python
n = 10
while n > 1:
    n //= 2
    print(n)
```

**Quick check.** What gets printed if `n` starts at 1? What happens if the loop never changes `n`?

```text
Values of n in order:

My answer and notes:

```

### 3. Call a function passed as an argument

A **callback** is a function passed to another function. Trace which function runs when Python reaches `action(3)`.

```python
def add_two(n):
    return n + 2

def try_once(action):
    return action(3)

print(try_once(add_two))
```

**Quick check.** How could you change the argument to `try_once` so it doubles 3?

```text
Which function runs and what it returns:

My answer and notes:

```

## Class practice

<details>
<summary>Optional Warm-up</summary>

If you get stuck after the Worked Examples, try one or two tasks here. Then return to Class Practice.

**Fill one line.** Replace `...` so the loop moves to the next value. `count_steps(next_even)` should return `3`.

```python
def next_even(n):
    return n + 2 if n < 6 else 0


def count_steps(step):
    value = step(0)
    count = 0
    while value != 0:
        count += 1
        value = ...
    return count
```

**Write a function.** Write `count_large_steps(step, limit)`. Start with `step(0)` and stop at zero. Count the values strictly above `limit`. With `next_even`, try limits `2` and `6`. Expect `2` and `0`.

**Challenge.** Write `signed_totals(lines)`. Each string has an area and a signed integer, separated by `|`. Trim spaces and skip records without exactly two fields. Assume two-field records have a nonempty area and a valid integer. Return the total per area, including totals of zero. For `[" A | 3", "broken", "A|-3", "B|-2"]`, expect `{"A": 0, "B": -2}`.

</details>

Open [`practice.py`](practice.py) and replace each required `pass` with your code. Work through Questions 1–5 in order.

| # | Task | What to implement |
|---|---|---|
| 1 | At Least Two | `at_least_two(x, y, z)` checks whether at least two inputs are truthy. |
| 2 | Streak | `streak(n)` checks whether all digits show the same die face, from 1 to 6. |
| 3 | Final Digit | `final_digit(n)` adds the digits of a nonnegative integer repeatedly until one digit remains. |
| 4 | Hailstone | `hailstone(n)` starts at a positive integer. Halve an even value. Multiply an odd value by three and add one. Print each numbered update and return the number of updates to reach 1. Match the format in the example. |
| 5 | Shipping Logs | `parse_line(line)` cleans four fields and returns them as a tuple (a fixed sequence). Return `None` if the line has the wrong number of fields. `late_rate_by_mode(lines)` skips those malformed lines and returns each mode's late fraction rounded to two decimal places. |
| 6 | Patterned · optional | `patterned(n)` checks whether every odd digit has a larger even digit somewhere to its left. Scan the digits once. |

Questions 1–4 and 6 adapt CS 61A questions. See the source comments in `practice.py`. Shipping Logs is an original exercise in the DATASCI 200 format.

## Past Exam Practice

Choose one optional problem after Class Practice. Write your code in [`past_exam.py`](past_exam.py).

1. **Classify a number.** Read the definitions in the original question. Write `classify(n)` for an integer greater than 1. Try a number from each of the three categories. [CS 61A Fall 2022 Midterm 1 Q3(a), p. 5](https://cs61a.org/resources/fa22/mt1/61a-fa22-mt1.pdf#page=5)
2. **Keep the even digits.** Write `even_digits(text)` using a string of digits as input. Keep even digits in their original order, including any leading zeros in the result. Return an empty string when no digit qualifies. The original uses integers and a supplied digit test. [Adapted from CS 61A Fall 2023 Midterm 1 Q4(a), p. 8](https://cs61a.org/resources/fa23/mt1/61a-fa23-mt1.pdf#page=8)

## Homework

Open [`homework.py`](homework.py). The function descriptions and examples give the full requirements.

1. **Sum a Sequence** · Sum the terms produced by a callback. Zero marks the end.
2. **Close Enough** · Check whether one digit insertion, deletion, or replacement can turn one integer into another.
3. **Nearly Square** · Find the largest allowed product. Use the supplied `solve()` helper.
4. **Circular Toppings** · Each character is one slice. `M` means mushroom, `P` means pineapple, and `_` (underscore) means no topping. The last and first slices touch.

In a short written answer, explain what Hailstone prints and what it returns when it starts at 1. Submit your completed files and written answer.

## Check your work

From the ClassKicki root, run the line for the work you finished.

```bash
python3 exams/e1/check_practice.py
python3 exams/e1/check_practice.py --homework
python3 exams/e1/check_practice.py --challenge
```

The first command checks Questions 1–5. Use `--homework` for homework and `--challenge` for Patterned.

If an example fails, compare the expected result with what your code printed or returned.

For Past Exam Practice, run `python3 -m doctest -v exams/e1/past_exam.py`. This runs the examples for both optional problems.
