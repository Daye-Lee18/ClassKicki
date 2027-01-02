"""E2 Lists and dictionaries — student starter file

    python3 -m doctest -v 2_practice.py  # Run the examples.
"""


# ── 1. Strip (CS 61A sp24-mt2 Q4a) ───────────────────────────────
def is_strip(s):
    """Return True if each integer in s is exactly one more than the previous one.
    Return True for an empty list or a one-item list.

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

    if len(s) == 0 or len(s) == 1:
        return True
    else:
        for i in range(len(s)-1):
            if s[i+1] - s[i] != 1:
                return False
            
        return True


# ── 2. Only Up (CS 61A sp24-final Q2a) ───────────────────────────
def up(s):
    """Return a new list of items greater than every earlier item in s.
    Keep the first item, skip ties, and preserve the original order.
    Return [] if s is empty.

    >>> up([3, 1, 2, 5, 4, 5, 7, 6, 12, 11])
    [3, 5, 7, 12]
    >>> up([])
    []
    """
    # Write your code here.

    if len(s) == 0:
        return []

    else:
        new = [s[0]]

        for i in range(len(s)-1):
            if s[i+1] > new[-1]: # new[-1]은 신규리스트에서 가장 큰 수
                new.append(s[i+1])
        return new



# ── 3. Prefixes (CS 61A sp23-mt2 Q3a) ────────────────────────────
def prefix(s):
    """Return a new list of running totals (prefix sums) for the numbers in s.
    Each sum includes the item at that position. Return [] if s is empty.

    >>> prefix([1, 2, 3, 0, 4, 5])
    [1, 3, 6, 6, 10, 15]
    >>> prefix([2, 2, 2, 0, -5, 5])
    [2, 4, 6, 6, 1, 6]
    """
    # Write your code here.
    
    result = []
    total = 0

    for x in s:
        total += x
        result.append(total)
    return result



# ── 4. Swap Meet (CS 61A sp25-final Q3) ──────────────────────────
def swap(s, t, u):
    """Return a new list with the items at positions t and u exchanged.
    Positions start at zero and are valid. They may be equal.
    Leave s unchanged.

    >>> letters = ['p', 'q', 'r', 's']
    >>> swap(letters, 0, 2)
    ['r', 'q', 'p', 's']
    >>> letters
    ['p', 'q', 'r', 's']
    """
    
    k = s[:]
    k[t], k[u] = k[u], k[t]

    return k


# ── 5. Exclusive (CS 61A fa25-mt2 Q4a) ───────────────────────────
def exclude(s, x):
    """Return a new list without items equal to x under Python ==.
    Keep the remaining items in their original order. Leave s unchanged.

    >>> a = [3, 4, 5, 3.0, 6, 5, 3]
    >>> exclude(a, 3)
    [4, 5, 6, 5]
    >>> a
    [3, 4, 5, 3.0, 6, 5, 3]
    """
    # Write your code here.
    
    k = []

    for item in s:
        if item != x:
            k.append(item)
    return k


# ── 6. Warehouse shelves (DATASCI 200-style grids) ──────────
SHELF = [
    [3, 0, 5, 1],
    [0, 2, 0, 4],
    [7, 1, 0, 0],
]

def shelf_display(grid):
    """Return a string for the stock grid, one line per row.
    Use "." (a dot) for 0, an empty slot. Put one space between entries.
    Put "\\n" (a line break) between rows only. Return "" for an empty grid.

    >>> print(shelf_display(SHELF))
    3 . 5 1
    . 2 . 4
    7 1 . .
    """

    if not grid:
        return ""

    lines = []
    for row in grid:
        line = " ".join("." if x == 0 else str(x) for x in row)
        lines.append(line)

    return "\n".join(lines)


SHELF = [
    [3, 0, 5, 1],
    [0, 2, 0, 4],
    [7, 1, 0, 0],
]

def region_sum(grid, top, left, bottom, right): # 좌표라고 인지하고 풀어보자
    """Return the total stock from (top, left) to (bottom, right).
    Positions start at zero. The corner positions are valid and ordered.
    Include both end rows and both end columns. Leave the grid unchanged.

    >>> region_sum(SHELF, 0, 0, 1, 1)
    5
    >>> region_sum(SHELF, 1, 1, 2, 3)
    7
    """
    # Write your code here.
    
    total = 0

    for row in range(top, bottom+1):
        for col in range(left, right+1):
            total += grid[row][col]
    
    return total



