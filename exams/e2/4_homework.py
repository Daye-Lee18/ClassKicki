"""E2 Lists and dictionaries — student starter file

    python3 -m doctest -v 4_homework.py  # Run the examples.
"""


# ── 1. Make Tens (CS 61A fa24-final Q3) ──────────────────────────
def tens(s):
    """Return True if the running totals hit every positive multiple of 10
    up to sum(s). Assume s contains positive integers.
    For [9, 2], the totals are 9 and 11, so the answer is False.
    If the sum is less than 10, return True.

    >>> tens([3, 2, 2, 3, 6, 2, 2, 4, 1, 5, 2])
    True
    >>> tens([3, 2, 2, 3, 6, 2, 6, 1, 5, 2])
    False
    """
    # Write your code here.
    pass


# ── 2. Drip (CS 61A sp24-mt2 Q4b) ★★★ Challenge ───────────────────────
def drip(s, t):
    """Return True if you can use all items in s and t to make one strip.
    Both lists contain integers, and s has at least one item.
    Start with s[0]. Keep the order within each list.
    In a strip, each integer is exactly one more than the previous one.

    >>> drip([1, 3, 5], [2, 4, 6])
    True
    >>> drip([1, 4, 5], [2, 3, 6])
    True
    >>> drip([2, 4, 5], [1, 3, 6])
    False
    >>> drip([1, 2, 4, 5], [1, 3, 6])
    False
    >>> drip([1, 5, 4], [2, 3, 6])
    False
    >>> drip([2], [3, 4, 5])
    True
    """
    # Write your code here.
    pass


# 3. Longest pairing (adapted from CS 61A Fall 2023 Final Q4(a))
def longest_pairing(values):
    """Return a longest list of adjacent pairs from values.

    Each pair is a tuple (two values in parentheses) from neighboring positions.
    Take pairs from left to right. Leave at least one unused item between pairs.
    Assume the list has length 3*n - 1 for a positive integer n.
    Do not change the input list.

    >>> longest_pairing([8, 0, 4, 4, 7])
    [(8, 0), (4, 7)]
    >>> longest_pairing(["a", "b"])
    [('a', 'b')]
    """
    # Write your code here.
    pass


# 4. Hourly activity counts (adapted from Data C100 Fall 2024 Midterm Q2(d))
def count_by_hour(records):
    """Return a dictionary mapping each hour to its activity count.

    Each record is an (hour, activity) tuple (two values in parentheses).
    The hour is an integer from 0 to 23, or None (missing). Skip only None.
    Count hour 0 as midnight. Count every record, even if names repeat.

    >>> count_by_hour([(0, "open"), (None, "submit"), (9, "open"), (0, "submit")])
    {0: 2, 9: 1}
    >>> count_by_hour([(None, "open")])
    {}
    """
    # Write your code here.
    pass
