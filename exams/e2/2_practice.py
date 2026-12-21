"""E2 Lists and dictionaries — student starter file

    python3 -m doctest -v 2_practice.py  # Run the examples.
"""


# ── 1. Strip (CS 61A sp24-mt2 Q4a) ───────────────────────────────
def is_strip(s):
    """Return whether list s is a strip: each number is one more than the one before.

    >>> is_strip([3, 4, 5, 6])
    True
    >>> is_strip([3, 4, 5, 4, 6])
    False
    >>> is_strip([5])
    True
    >>> is_strip([])
    True
    """
    # Write your code here.
    pass


# ── 2. Only Up (CS 61A sp24-final Q2a) ───────────────────────────
def up(s):
    """Return the elements of s that are larger than every element before them.

    >>> up([3, 1, 2, 5, 4, 5, 7, 6, 12, 11])
    [3, 5, 7, 12]
    >>> up([])
    []
    """
    # Write your code here.
    pass


# ── 3. Prefixes (CS 61A sp23-mt2 Q3a) ────────────────────────────
def prefix(s):
    """Return the running totals (prefix sums) of s.

    >>> prefix([1, 2, 3, 0, 4, 5])
    [1, 3, 6, 6, 10, 15]
    >>> prefix([2, 2, 2, 0, -5, 5])
    [2, 4, 6, 6, 1, 6]
    """
    # Write your code here.
    pass


# ── 4. Swap Meet (CS 61A sp25-final Q3) ──────────────────────────
def swap(s, t, u):
    """Return a NEW list like s but with the elements at positions t and u swapped.
    s itself must not change.

    >>> letters = ['p', 'q', 'r', 's']
    >>> swap(letters, 0, 2)
    ['r', 'q', 'p', 's']
    >>> letters
    ['p', 'q', 'r', 's']
    """
    # Write your code here.
    pass


# ── 5. Exclusive (CS 61A fa25-mt2 Q4a) ───────────────────────────
def exclude(s, x):
    """Return a new list with every element of s except those equal to x. Do not change s.

    >>> a = [3, 4, 5, 3.0, 6, 5, 3]
    >>> exclude(a, 3)
    [4, 5, 6, 5]
    >>> a
    [3, 4, 5, 3.0, 6, 5, 3]
    """
    # Write your code here.
    pass


# ── 6. Warehouse shelves (DATASCI 200-style grids) ──────────
SHELF = [
    [3, 0, 5, 1],
    [0, 2, 0, 4],
    [7, 1, 0, 0],
]


def shelf_display(grid):
    """Return the shelf as text: one line per row, numbers separated by one space, '.' for an empty slot (0).

    >>> print(shelf_display(SHELF))
    3 . 5 1
    . 2 . 4
    7 1 . .
    """
    # Write your code here.
    pass


def region_sum(grid, top, left, bottom, right):
    """Return the total stock in rows top..bottom and columns left..right (both ends included).

    >>> region_sum(SHELF, 0, 0, 1, 1)
    5
    >>> region_sum(SHELF, 1, 1, 2, 3)
    7
    """
    # Write your code here.
    pass
