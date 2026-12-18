"""E1 Functions, loops and strings — student starter file

    python3 -m doctest -v practice.py  # Run the examples.
"""


# ── 1. At Least Two (CS 61A sp25-mt1 Q5) ─────────────────────────
def at_least_two(x, y, z):
    """Return True if at least two of x, y, z are true values.

    >>> at_least_two(2, 6, 10)
    True
    >>> at_least_two(2, 0, 10)
    True
    >>> at_least_two(0, 6, 0)
    False
    """
    # Write your code here.
    pass


# ── 2. Streak (CS 61A sp24-mt1 Q4a) ──────────────────────────────
def streak(n):
    """Return whether n is a dice integer (digits 1-6 only) whose digits are all the same.

    >>> streak(22222)
    True
    >>> streak(4)
    True
    >>> streak(22322)
    False
    >>> streak(99999)
    False
    """
    # Write your code here.
    pass


# ── 3. Final Digit (CS 61A fa24-mt1 Q3) ──────────────────────────
def final_digit(n):
    """Sum the digits of n repeatedly until one digit is left.

    >>> final_digit(321)        # 3 + 2 + 1 = 6
    6
    >>> final_digit(987)        # 24 -> 6
    6
    >>> final_digit(989898989)  # 77 -> 14 -> 5
    5
    """
    # Write your code here.
    pass


# ── 4. Hailstone (CS 61A sp25-mt1 Q4, complete-function adaptation) ────────
def hailstone(n):
    """Print numbered updates of the hailstone sequence. Return the number of updates.

    >>> hailstone(10)
    1 10 -> 5
    2 5 -> 16
    3 16 -> 8
    4 8 -> 4
    5 4 -> 2
    6 2 -> 1
    6
    """
    # Write your code here.
    pass


# ── 5. Shipping logs (DATASCI 200-style text parsing and counting) ──
LOG = [
    "2026-12-01|A1001|Standard Class|on time",
    "2026-12-01|A1002|First Class|late",
    "2026-12-02|A1003|Standard Class|late",
    "2026-12-02|A1004|Second Class|on time",
    "2026-12-03|A1005|First Class|late",
    "2026-12-03|  A1006 | standard class |ON TIME",
    "bad line",
]


def parse_line(line):
    """Split one log line into (date, order_id, mode, status).
    Strip spaces, mode in Title Case, status in lower case. Return None for a broken line.

    >>> parse_line("2026-12-03|  A1006 | standard class |ON TIME")
    ('2026-12-03', 'A1006', 'Standard Class', 'on time')
    >>> parse_line("bad line") is None
    True
    """
    # Write your code here.
    pass


def late_rate_by_mode(lines):
    """Return {mode: late rate} rounded to 2 digits. Skip broken lines.

    >>> late_rate_by_mode(LOG)
    {'Standard Class': 0.33, 'First Class': 1.0, 'Second Class': 0.0}
    """
    # Write your code here.
    pass


# ── 6. Optional challenge: Patterned (CS 61A fa25-mt1 Q3) ────────────────────────────
def patterned(n):
    """Return whether every odd digit of n has a larger even digit somewhere before it.
    Go through the digits only once (right to left with % and //).

    >>> patterned(4123827)
    True
    >>> patterned(2468)
    True
    >>> patterned(1)
    False
    >>> patterned(8192)
    False
    >>> patterned(238)
    False
    """
    # Write your code here.
    pass
