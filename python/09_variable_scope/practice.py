"""Chapter 09 · Practice. Complete each task in order.
Keep existing examples. Write predictions in the comments.
"""


rate = 3


# P1 · shipping_cost · Easy
def shipping_cost(boxes):
    """Return the cost for a nonnegative integer number of boxes.
    Each box costs the current module rate. Do not hard-code the price.

    >>> shipping_cost(4)
    12
    >>> shipping_cost(0)
    0
    """
    pass


# P2 · Read a global · Easy
# The module sets rate = 3. A function only reads rate. The module changes rate to 5
# before calling it. Which value is read?
# Your prediction and reason:


# P3 · special_cost · Medium
def special_cost(boxes, rate):
    """Use the rate passed to this call. Both inputs are nonnegative integers.
    Return the total price. The module rate must stay at 3.

    >>> special_cost(2, 8)
    16
    >>> special_cost(2, 0)
    0
    >>> special_cost(1, 5), rate
    (5, 3)
    """
    pass


# P4 · Local assignment · Medium
# Predicted error and reason:
def increment(rate):
    """A module defines rate = 3. A function starts with rate = rate + 1. Predict the
    error and fix it without changing the module. Write increment(rate) to return
    the increased value.

    >>> increment(3), rate
    (4, 3)
    >>> increment(0)
    1
    """
    pass


# P5 · compare_costs · Hard
def compare_costs(boxes, rate):
    """Return (special cost, standard cost) for the same number of boxes.
    Use both functions above. Does shipping_cost see this local rate?
    The standard rate is 3. Inputs are nonnegative integers.

    >>> compare_costs(2, 8)
    (16, 6)
    >>> compare_costs(1, 0)
    (0, 3)
    >>> compare_costs(0, 7)
    (0, 0)
    """
    pass


# P6 · Save a snapshot · Hard
def add_stop(path):
    """Given. Append the next stop to the supplied path."""
    path.append(9)


def snapshot(path):
    """Save a snapshot of a list of integers before a second function appends 9. Use
    the provided add_stop(path) inside snapshot(path). Starting at [2], the saved
    result must remain [2] while the caller sees [2,9].

    >>> path = [2]; snapshot(path), path
    ([2], [2, 9])
    >>> path = []; snapshot(path), path
    ([], [9])
    """
    pass
