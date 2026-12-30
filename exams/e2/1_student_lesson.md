# E2 · Lists, dictionaries, and grids

## Which file do I open?

| Step | File | What to do |
|---|---|---|
| 1 | `1_student_lesson.md` | Read the lesson and its examples. |
| 2 | [`2_practice.py`](2_practice.py) | Write your answers to the class problems. |
| 3 | [`3_past_exam_practice.md`](3_past_exam_practice.md) and [`3_past_exam_practice.py`](3_past_exam_practice.py) | Read the optional past-exam questions in the Markdown file. Write your code in the Python file. |
| 4 | [`4_homework.py`](4_homework.py) | Write your homework answers. |

## Before class

Allow 15 minutes. Read the Quick Reference and trace the two short examples. Write one prediction and circle any English word you cannot explain yet.

| Task word | Meaning |
|---|---|
| **Return** | Send a result back to the caller, as in `return [2, 4]`. |
| **Consecutive** | In order with no gaps, as in `4, 5, 6`. |
| **Preserve** | Keep the original value or order. |
| **Inclusive** | Include both endpoints, such as rows 1 through 3. |
| **Strictly greater** | Use `>`. Equality does not count. |

## Quick reference

| Concept | What to remember |
|---|---|
| **Index** (a position) | List indices start at zero. A slice (part of a list) excludes its stop index. |
| **Shallow copy** (a copy of the outer list) | For any Python list, `b = a[:]` makes a **shallow copy**. The outer list is new. Both lists still refer to the same items. |
| **Dictionary** (a lookup table of keys and values) | `.get()` is a dictionary method (a function called on a dictionary). `stock.get(key, 0)` returns the value for the key, or `0` if the key is missing. |
| **Running total** (the sum so far) | Keep the previous total instead of adding earlier items again. |
| **Grid** (a list of rows) | `grid[row][column]` selects the row first. |

## Read and trace

### 1. Track a copy and a shared list

**How much of the list will you change?**

Assume `a` is a list of rows, such as `[[1], [2]]`.

| Code | Outer list | Inner lists (rows) |
|---|---|---|
| `b = a` | Shared | Shared |
| `b = a[:]` | New | Shared |
| `b = a.copy()` | New | Shared |
| `b = [row[:] for row in a]` | New | New |
| `b = copy.deepcopy(a)` | New | New |

- **Change only the outer list** · Use `b = a[:]`.
- **Edit cells in a grid of numbers** · Use `b = [row[:] for row in a]`. Each row gets a copy. Objects inside each row are still shared.
- **Edit lists or dictionaries nested deeper inside** · Run `import copy`, then use `b = copy.deepcopy(a)`.

| Task | Original and copy | Change | Result in `b` |
|---|---|---|---|
| Remove a delivery from a draft schedule | `a = ['A', 'B']`<br>`b = a[:]` | `b.pop()` | `['A']` |
| Update one shelf count | `a = [[3, 5], [2, 4]]`<br>`b = [row[:] for row in a]` | `b[0][1] = 9` | `[[3, 9], [2, 4]]` |
| Add an item to a draft order | `a = [{'items': ['tea']}]`<br>`b = copy.deepcopy(a)` | `b[0]['items'].append('rice')` | `[{'items': ['tea', 'rice']}]` |

In all three examples, `a` keeps its original value. In the last example, copying each dictionary alone would still share its item list.

**What if you copy only the outer list?**

Start each example with `a = [[1], [2]]` and `b = a[:]`.

| Change | What happens to `a`? |
|---|---|
| `b[0] = [9]` | It stays `[[1], [2]]`. Only a slot in `b` changes. |
| `b[0].append(3)` | It becomes `[[1, 3], [2]]`. Both lists share the first inner list. |

```python
stock = [[2], [4]]
same_stock = stock
copy_of_stock = stock[:]
same_stock[0].append(1)
same_stock.append([6])
print(copy_of_stock)
```

**Quick Check.** Which changes can you see through the copy? Draw the outer and inner lists.

```text
My prediction:

My answer and notes:

```

### 2. Look up a value by key

```python
stock = {"tea": 4, "rice": 0}
print(stock.get("rice", 9))
print(stock.get("coffee", 9))
```

**Quick Check.** Which lookup uses the default, and why?

```text
My prediction:

My answer and notes:

```

## Class practice

<details>
<summary>Optional Warm-up</summary>

**Count the work, then find a pair**

If you need more practice, pick one or two tasks before you start the class problems.

Write down how many times the inner action runs when the input has four items.

**1. Fill in one line**

A **prefix sum** (the sum from the start through one position) can reuse the previous total. Replace `...` (the blank to fill) with one line that updates the total.

```python
def prefix_totals(values):
    result = []
    total = 0
    for value in values:
        ...
        result.append(total)
    return result
```

`prefix_totals([2, -1, 4])` returns `[2, 1, 5]`.

<details>
<summary>📖 Functions and options</summary>

- `append(value)` adds the current total to the end of the output list.

</details>

**2. Write the function**

Write `has_pair(values, target)`. Return whether two distinct positions add to the target. Use a set (a collection that stores distinct values) to remember numbers you have seen. Test `[5]`, `[5, 5]`, and `[8, 2]` with target 10. Expect `False`, `True`, and `True`.

**Compare the work.** With four values and no match, testing all pairs takes six comparisons. The set method makes four membership checks. Explain which approach grows faster as the input grows.

**3. Solve without a hint**

Write `has_repeat_within(values, gap)`. Return whether equal values occur at two different positions. Their index difference must be at most `gap`. The gap is a nonnegative integer. Aim to scan the list once.

`has_repeat_within([4, 1, 4, 4], 1)` returns `True`. `has_repeat_within([4, 1, 4], 1)` returns `False`.

</details>

Use [`2_practice.py`](2_practice.py). In class, read Strip together and predict one result. After class, work through the tasks in order. For each one, name the input, the return value, and anything that must stay unchanged.

| # | Problem | What to implement | Original exam |
|---|---|---|---|
| 1 | Strip | Return `True` if each number is exactly one more than the number before it. Empty lists and lists with one item qualify. | [CS 61A Spring 2024 Midterm 2 Q4(a), p. 8](https://cs61a.org/resources/sp24/mt2/61a-sp24-mt2.pdf#page=8) |
| 2 | Only Up | Return the first item and any later item greater than every earlier one. Keep their original order. Return `[]` for an empty list. | [CS 61A Spring 2024 Final Q2(a), p. 4](https://cs61a.org/resources/sp24/final/61a-sp24-final.pdf#page=4) |
| 3 | Prefix Sums | Return a new list. Each answer includes all values from the start up to that position. For `[2, 3, 4]`, return `[2, 5, 9]`. | [CS 61A Spring 2023 Midterm 2 Q3(a), p. 6](https://cs61a.org/resources/sp23/mt2/61a-sp23-mt2.pdf#page=6) |
| 4 | Swap | Exchange the entries at two valid positions in a new list. Positions start at zero and may be equal. Keep the input unchanged. | [CS 61A Spring 2025 Final Q3, p. 5](https://cs61a.org/resources/sp25/final/61a-sp25-final.pdf#page=5) |
| 5 | Exclude | Return a new list in the original order. Omit every item equal to the target under `==`. For example, `3` and `3.0` are equal. Keep the input unchanged. | [CS 61A Fall 2025 Midterm 2 Q4(a), p. 7](https://cs61a.org/resources/fa25/mt2/61a-fa25-mt2.pdf#page=7) |

### 6. Warehouse Shelf

**6A · Display.** `shelf_display(grid)` returns a string with one line per row. Put one space between entries. Use `.` (a dot) for `0`, an empty slot. Use `\n` (a line break) between rows only. Return an empty string for an empty grid. For `[[4, 0], [2, 8]]`, the returned string is `"4 .\n2 8"`.

**6B · Add a region.** `region_sum(grid, top, left, bottom, right)` returns a number. Positions start at zero. The corner positions are valid and ordered. Include both end rows and both end columns. In the example grid, rows 0–1 and column 1 give `8`.

## Past Exam Practice

After Class Practice, open the [past exam questions](3_past_exam_practice.md). Write your code in [the practice file](3_past_exam_practice.py).

## Homework

Open [`4_homework.py`](4_homework.py). Submit the code and the short answers below.

1. **Make Tens** · [CS 61A Fall 2024 Final Q3, p. 5](https://cs61a.org/resources/fa24/final/61a-fa24-final.pdf#page=5)
2. **Drip · challenge** · [CS 61A Spring 2024 Midterm 2 Q4(b), p. 9](https://cs61a.org/resources/sp24/mt2/61a-sp24-mt2.pdf#page=9)
3. **Longest Pairing** · [CS 61A Fall 2023 Final Q4(a), p. 7](https://cs61a.org/resources/fa23/final/61a-fa23-final.pdf#page=7)
4. **Count by Hour** · [Data C100 Fall 2024 Midterm Q2(d), p. 7](https://ds100.org/sp26/assets/exams/fa24/fa24_mt.pdf#page=7)

Start with Make Tens and Count by Hour. Drip is the challenge. Add one example of your own to the function you understand best. Bring one English instruction you want to review in the E1–E2 review session. Before E3, preview **class**, **instance**, and **method** in its Quick Reference.

### Short answers

1. When would you choose a list? When would you choose a dictionary? Compare membership checks for list values and dictionary keys.
2. Explain how assigning a second name differs from taking a slice. Why can a function change the list it receives?
3. Predict the output of Q4(a)–(d) before running the original code. Draw the shared lists first. [CS 61A Spring 2026 Midterm Q4, p. 7](https://cs61a.org/resources/sp26/mt2/61a-sp26-mt2.pdf#page=7)

For the second question, try this smaller example.

```python
s = [1, 2, 3]
t = s
u = s[:]
t.append(4)
u[0] = "x"
print(s, t, u, s is t, s == u)
```

<details>
<summary>Extra Reading</summary>

- [mybook Chapter 6 · Lists](https://daye-lee18.github.io/mybook/_pages/basics/6_list.html)
- [mybook Chapter 7 · Dictionaries, tuples, and sets](https://daye-lee18.github.io/mybook/_pages/basics/7_dict_tuple_set.html)

</details>
