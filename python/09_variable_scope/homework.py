"""Chapter 9 · Homework. Original exercises.
Leave the module variables unchanged. Return values instead of printing.
"""

limit = 3
fees = [2, 4]


# 1. Read the current module limit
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


# 2. Use a local limit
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


# 3. Start each call with a fresh count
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


# 4. A local name can refer to a shared list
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


# In one sentence, why does changing the limit parameter in days_over
# leave the module limit unchanged?
# Your answer:
