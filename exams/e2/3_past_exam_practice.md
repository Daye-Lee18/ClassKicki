## Past Exam Practice

Try these after Class Practice. Open the original exam and read the linked question first.

### 1. Sparse list lookup · Foundation

Adapted from [CS 61A Fall 2020 Midterm 2 Q3(b), p. 11 (3 points)](https://cs61a.org/resources/fa20/mt2/61a-fa20-mt2.pdf#page=11). See [p. 9 for the setup](https://cs61a.org/resources/fa20/mt2/61a-fa20-mt2.pdf#page=9).

A **sparse list** (a list stored as one common value plus exceptions) has length `n`. The dictionary `others` maps each exception's index to its value.

Turn the exam method into a function, `sparse_item(n, common, others, i)`. Here `n` is the length, `common` is the default value, and `i` is a non-negative integer index. Indices start at zero. Return `'out of range'` when `i >= n`. Otherwise return the value at `i`. Leave `others` unchanged.

For `n = 4`, `common = 7`, and `others = {1: 0}`, try indices `1`, `3`, and `4`. Expect `0`, `7`, and `'out of range'`.

### 2. Expand a grid · Intermediate

[CS 61A Spring 2018 Midterm 2 Q3(c), p. 5 (4 points)](https://cs61a.org/resources/sp18/mt2/61a-sp18-mt2.pdf#page=5).

Implement `expand(g, h, w, fill)`. The input grid `g` is rectangular (all rows have the same length). An empty grid starts with zero rows and zero columns. The targets `h` and `w` are non-negative integers. Add columns on the right and rows at the bottom. Use `fill` for each new cell. Keep existing cells. Change `g` in place (update the original list) and return that same list.

Try `expand([[8, 9]], 2, 1, 0)`. The new row needs two columns, so the result is `[[8, 9], [0, 0]]`.
