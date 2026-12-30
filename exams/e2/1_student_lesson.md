# E2. Lists, dictionaries, and grids

## Which file do I open?

| Step | File | What to do |
|---|---|---|
| 1 | `1_student_lesson.md` | Read the lesson and its examples. |
| 2 | [`2_practice.py`](2_practice.py) | Write your answers to the class problems. |
| 3 | [`3_past_exam_practice.md`](3_past_exam_practice.md) and [`3_past_exam_practice.py`](3_past_exam_practice.py) | Read the optional past-exam questions in the Markdown file. Write your code in the Python file. |
| 4 | [`4_homework.py`](4_homework.py) | Write your homework answers. |

## Before class

Allow 15 minutes. Read the Revision Sheet and trace the first two Worked Examples. Write one prediction and circle any English word you cannot explain yet.

| Task word | Meaning |
|---|---|
| **Return** | Send a result back to the caller, as in `return [2, 4]`. |
| **Consecutive** | In order with no gaps, as in `4, 5, 6`. |
| **Preserve** | Keep the original value or order. |
| **Inclusive** | Include both endpoints, such as rows 1 through 3. |
| **Strictly greater** | Use `>`. Equality does not count. |

## Revision Sheet

| Need | Pattern | Boundary or trap |
|---|---|---|
| Read by position | `s[0]`, `s[-1]`, `s[start:stop]` | Indexing (reading by position) can fail on an empty list. A slice (part of a list) excludes the stop index. |
| Keep the original list | `result = s[:]` | For any Python list, `b = a[:]` makes a **shallow copy**. The outer list is new. Both lists still refer to the same items. |
| Look up a dictionary key (its lookup name) | `.get()` is a dictionary method. `stock.get(key, 0)` returns the value for the key, or `0` if the key is missing. | `key in stock` checks keys. List membership may scan every item. Dictionary key lookup is usually constant time (about the same work as the dictionary grows). |
| Accumulate as you scan | Update a running total (the sum so far), then append it to the result. | Initialising the total inside the loop loses earlier values. |
| Read a grid | `grid[row][col]` | If a region includes its last row and column, add one to each range's stop. |

## Worked Examples

### Index and slice

Point to each position before running the example. The list starts at index zero. The stop value is excluded in both slicing and `range()`.

```python
s = [10, 20, 30, 40, 50]
print(s[0], s[-1], len(s))
print(s[1:3], s[:2], s[3:])
print(list(range(3, 3 + 4)))
```

**Quick Check.** If `s = [10, 20, 30]`, what is `s[1:3]`?

```text
My prediction:

My answer and notes:

```

### Mutability and shared references

**Mutability** (the ability to change an object in place) lets both names see a change to their shared list. Predict which names show the new element before running the example.

```python
a = [1, 2, 3]
b = a
c = a[:]
a.append(4)
print(a, b, c)
print(a is b, a is c, a == c)

def add_one(s):
    s.append(1)

add_one(c)
print(c)
```

**Quick Check.** If two names refer to one list, what happens when a function appends to the list?

```text
My prediction:

My answer and notes:

```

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

**Try another input**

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

### Rows, columns, and dictionary items

```python
grid = [[1, 2, 3],
        [4, 5, 6]]
print(grid[1][2])
for row in grid:
    print(" ".join(str(x) for x in row))

stock = {"apple": 3, "pear": 0, "kiwi": 5}
for name in sorted(stock):
    print(name, stock[name])
print(list(stock.items()))
```

**Quick Check.** In `grid[1][2]`, which index identifies the row? Which value does Python read?

```text
My prediction:

My answer and notes:

```

**Try another input**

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

### Track a running total and a count by key

Use one number when you need the total for every row. Use a dictionary when you need a separate count for each key. Trace the second row before running the code.

| Row | Running total | Counts so far |
|---|---:|---|
| Start | 0 | empty |
| North, 2 units | 2 | North: 1 |
| South, 4 units | 6 | North: 1, South: 1 |
| North, 3 units | 9 | North: 2, South: 1 |

```python
e2_deliveries = [("North", 2), ("South", 4), ("North", 3)]
e2_running_total = 0
e2_delivery_counts = {}
for region, units in e2_deliveries:
    e2_running_total += units
    e2_delivery_counts[region] = e2_delivery_counts.get(region, 0) + 1
print(e2_running_total, e2_delivery_counts)
```

**Quick Check.** Why is North counted twice even though it has five units?

```text
My prediction:

My answer and notes:

```

### Count keys with collections.Counter

How many deliveries went to each region? Each row counts once, regardless of units.
Use a dictionary when you need custom updates. Use Counter for simple frequencies (counts per value).

```python
from collections import Counter

regions = ["North", "South", "North"]
manual = {}
for region in regions:
    manual[region] = manual.get(region, 0) + 1

counts = Counter(regions)
print(manual == counts)
print(counts["North"], counts["West"])
print(counts.most_common(1))
```

Counter is a dictionary subclass (a dictionary with extra counting methods).
A missing key returns zero. A regular dictionary needs .get(key, 0) for that behavior.

**Quick Check.** Add another South delivery. What changes in the two counts for North and South?

```text
My prediction:

My answer and notes:

```

## Time & Space Complexity

**Time complexity** describes how the work grows with input size.
**Space complexity** here measures extra memory beyond the input.
**Big O** describes a growth bound, not seconds or bytes.

Let **n** count deliveries and **k** count distinct regions.

**How much work does a larger input take?**

| Time complexity | Example | n = 100 | n = 1,000,000 |
|---|---|---:|---:|
| O(1) | Read the first delivery by index. | 1 | 1 |
| O(log₂ n) | Halve the search range each time. | About 7 | About 20 |
| O(n) | Visit each delivery once. | 100 | 1,000,000 |
| O(n²) | Compare each delivery with every delivery, including itself. | 10,000 | 1,000,000,000,000 |

These examples count steps. Actual runtime depends on the work each step takes.

**Why only 20 steps?** Binary search uses delivery IDs already sorted in order.
Check the middle ID. If it differs, discard half the remaining IDs.
For eight IDs, the search range shrinks like this: 8 → 4 → 2 → 1.
For a million IDs, 20 halvings suffice because 2²⁰ = 1,048,576.

**How much extra memory do we need?**

Imagine 1,000 deliveries across three regions. A count table needs only three entries.

| Task | Time | Extra space | Why |
|---|---|---|---|
| Read one list item by index | O(1) | O(1) | Go directly to its position. |
| Count North with regions.count("North") | O(n) | O(1) | Read every row and keep one total. |
| Build Counter(regions) | O(n) average | O(k) | Read every row and keep one total per region. |
| Look up counts["North"] after building | O(1) average | O(1) | Use the stored total. |
| Compare every delivery with every delivery | O(n²) | O(1) | Two full loops make n × n comparisons. Keep only a running count. |

Assume short region names. O(1) means constant work. O(n) means linear growth.
When n doubles, a full scan doubles. Comparing every pair takes four times as much work.

**Which approach fits?** For one query, scan once. For repeated queries, build the table once.
For 100 queries on 1,000 deliveries, repeated scans visit 100,000 rows.
The table needs one pass over 1,000 rows, then 100 lookups.

**Quick Check.** Every delivery has the same region. If n doubles, how many keys do you store?

```text
My prediction:

My answer and notes:

```

## Class Practice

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

### Question 1. Strip

Return `True` if each number is exactly one more than the number before it. Empty lists and lists with one item qualify. Adapted from [CS 61A Spring 2024 Midterm 2 Q4(a), p. 8](https://cs61a.org/resources/sp24/mt2/61a-sp24-mt2.pdf#page=8).

### Question 2. Only Up

Return the first item and any later item greater than every earlier one. Keep their original order. Return `[]` for an empty list. Adapted from [CS 61A Spring 2024 Final Q2(a), p. 4](https://cs61a.org/resources/sp24/final/61a-sp24-final.pdf#page=4).

### Question 3. Prefix Sums

Return a new list. Each answer includes all values from the start up to that position. For `[2, 3, 4]`, return `[2, 5, 9]`. Adapted from [CS 61A Spring 2023 Midterm 2 Q3(a), p. 6](https://cs61a.org/resources/sp23/mt2/61a-sp23-mt2.pdf#page=6).

### Question 4. Swap

Exchange the entries at two valid positions in a new list. Positions start at zero and may be equal. Keep the input unchanged. Adapted from [CS 61A Spring 2025 Final Q3, p. 5](https://cs61a.org/resources/sp25/final/61a-sp25-final.pdf#page=5).

### Question 5. Exclude

Return a new list in the original order. Omit every item equal to the target under `==`. For example, `3` and `3.0` are equal. Keep the input unchanged. Adapted from [CS 61A Fall 2025 Midterm 2 Q4(a), p. 7](https://cs61a.org/resources/fa25/mt2/61a-fa25-mt2.pdf#page=7).

### Question 6. Warehouse Shelf

**6A · Display.** `shelf_display(grid)` returns a string with one line per row. Put one space between entries. Use `.` (a dot) for `0`, an empty slot. Use `\n` (a line break) between rows only. Return an empty string for an empty grid. For `[[4, 0], [2, 8]]`, the returned string is `"4 .\n2 8"`.

**6B · Add a region.** `region_sum(grid, top, left, bottom, right)` returns a number. The first and last rows are `top` and `bottom`. The first and last columns are `left` and `right`. Positions start at zero. The corner positions are valid and ordered. Include both end rows and both end columns. In the example grid, rows 0–1 and column 1 give `8`.

## Past Exam Practice

After Class Practice, open the [past exam questions](3_past_exam_practice.md). Write your code in [the practice file](3_past_exam_practice.py).

### 1. Sparse list lookup · Foundation

[Read the question](3_past_exam_practice.md#1-sparse-list-lookup--foundation)

### 2. Expand a grid · Intermediate

[Read the question](3_past_exam_practice.md#2-expand-a-grid--intermediate)

## Homework

Open [`4_homework.py`](4_homework.py). Submit the code and the short answers below.

| # | Task | Past exam |
|---|---|---|
| 1 | **Make Tens.** Return whether the running totals hit every positive multiple of ten up to the full sum. For `[9, 2]`, they skip `10`. | [CS 61A Fall 2024 Final Q3, p. 5](https://cs61a.org/resources/fa24/final/61a-fa24-final.pdf#page=5) |
| 2 | **Drip.** Use every item from both lists, starting with the first item of `s`. Keep each list's order. Return whether the result increases by exactly one each time. | [CS 61A Spring 2024 Midterm 2 Q4(b), p. 9](https://cs61a.org/resources/sp24/mt2/61a-sp24-mt2.pdf#page=9) |
| 3 | **Longest pairing.** Return as many pairs of neighboring items as possible, from left to right. Leave at least one unused item between pairs. | Adapted from [CS 61A Fall 2023 Final Q4(a), p. 7](https://cs61a.org/resources/fa23/final/61a-fa23-final.pdf#page=7) |
| 4 | **Count by hour.** Return a dictionary of activity counts by hour. Skip `None` (a missing hour) and count `0` (midnight). | Adapted from [Data C100 Fall 2024 Midterm Q2(d), p. 7](https://ds100.org/sp26/assets/exams/fa24/fa24_mt.pdf#page=7) |

The Data C100 exam uses pandas. Here the input is a list of pairs and the output is a dictionary. Midnight is a valid group.

### How to spot it · Homework

- **Make Tens.** The numbers are positive. If the running total skips a required multiple, it cannot return to it.
- **Drip.** The next value in the strip is fixed. Compare the next unused entry in each list.
- **Longest pairing.** Each pair uses two entries and needs a gap before the next pair. Choose the earliest positions that meet both rules.
- **Count by hour.** Each hour is a lookup key. Reject only the missing value before adding to the count.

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

### Extra practice

- Check whether a dictionary contains both directions of each pair. [CS 61A Fall 2025 Midterm 2 Q6(a)](https://cs61a.org/resources/fa25/mt2/61a-fa25-mt2.pdf#page=11)
- Practise list processing with *Advent of Code*. [CS 61A Fall 2022 Final Q4(a), p. 9](https://cs61a.org/resources/fa22/final/61a-fa22-final.pdf#page=9)

### Submit

Save `2_practice.py`, `4_homework.py`, and your written answers in `ClassKicki/exams/e2/`. Run `python3 check_cases.py homework` from that folder.

<details>
<summary>Extra Reading</summary>

- [mybook Chapter 6 · Lists](https://daye-lee18.github.io/mybook/_pages/basics/6_list.html)
- [mybook Chapter 7 · Dictionaries, tuples, and sets](https://daye-lee18.github.io/mybook/_pages/basics/7_dict_tuple_set.html)

- [mybook · Problem-solving tips: input size and complexity](https://daye-lee18.github.io/mybook/_pages/theory/0_tips.html#id1)
- [mybook · Lecture 1-1. Implementation](https://daye-lee18.github.io/mybook/_pages/theory/1_implementation.html)

</details>
