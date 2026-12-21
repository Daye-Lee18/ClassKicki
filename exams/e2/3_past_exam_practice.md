## Past Exam Practice

Try these after Class Practice. Open the original exam and read the linked question first.

### 1. Sparse list lookup · Foundation

Adapted from [CS 61A Fall 2020 Midterm 2 Q3(b), p. 11 (3 points)](https://cs61a.org/resources/fa20/mt2/61a-fa20-mt2.pdf#page=11). See [p. 9 for the setup](https://cs61a.org/resources/fa20/mt2/61a-fa20-mt2.pdf#page=9).

A **sparse list** (a list stored as one common value plus exceptions) has length `n`. The dictionary `others` maps each exception's index to its value.

Turn the exam method into a function, `sparse_item(n, common, others, i)`. Assume `i` is non-negative. Return `'out of range'` when `i >= n`. Otherwise return the value at `i`. Leave `others` unchanged.

For `n = 4`, `common = 7`, and `others = {1: 0}`, try indices `1`, `3`, and `4`. Expect `0`, `7`, and `'out of range'`.

### 2. Expand a grid · Intermediate

[CS 61A Spring 2018 Midterm 2 Q3(c), p. 5 (4 points)](https://cs61a.org/resources/sp18/mt2/61a-sp18-mt2.pdf#page=5).

Complete the blanks in the original `expand` function. It changes the grid in place (updates the original list) and returns that same list. Add `fill` wherever needed to reach at least `h` rows and `w` columns. Keep the grid rectangular (all rows have the same length).

Try `expand([[8, 9]], 2, 1, 0)`. The new row needs two columns, so the result is `[[8, 9], [0, 0]]`.
