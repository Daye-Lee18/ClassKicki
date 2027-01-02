"""Chapter 09 · Homework. Complete each task in order.
Keep existing examples. Write predictions in the comments.
"""


limit = 3
fees = [2, 4]


# H1 · is_late · Medium
def is_late(days):
    """Return True only when days exceeds the module limit.
    Assume days is a nonnegative integer. A delivery on the limit is on time.

    >>> is_late(4)
    True
    >>> is_late(3)
    False
    >>> is_late(0)
    False
    """
    pass


# H2 · days_over · Medium
def days_over(days, limit):
    """Return the days beyond this call's limit, or zero if on time.
    Both arguments are nonnegative integers. Keep the module limit unchanged.

    >>> days_over(5, 2)
    3
    >>> days_over(5, 7)
    0
    >>> days_over(5, 5), limit
    (0, 3)
    """
    pass


# H3 · Local limit · Medium
# Why does changing the parameter leave the module limit unchanged?
# Your answer:
def adjust(limit, change):
    """Write adjust(limit, change). Return the updated local limit, with a minimum of
    zero. For 3 and −5 return 0.

    >>> adjust(3, -5), limit
    (0, 3)
    >>> adjust(2, 4)
    6
    >>> adjust(0, 0)
    0
    """
    pass


# H4 · count_late · Hard
def count_late(deliveries):
    """Return how many deliveries are late under the module limit.
    Use is_late for each item. Keep the input list of nonnegative integers unchanged.

    >>> count_late([3, 4, 6, 1])
    2
    >>> count_late([5]), count_late([])
    (1, 0)
    >>> data = [1, 4]; count_late(data), data
    (1, [1, 4])
    """
    pass


# H5 · with_fee · Hard
def with_fee(amount):
    """Return a new list containing the module fees followed by amount.
    Assume amount is a nonnegative integer. Do not change fees or earlier results.

    >>> with_fee(5)
    [2, 4, 5]
    >>> with_fee(0), fees
    ([2, 4, 0], [2, 4])
    >>> with_fee(1) is with_fee(1)
    False
    """
    pass
