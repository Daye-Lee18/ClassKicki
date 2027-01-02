"""Chapter 9 · Variable scope. Leave the module variables unchanged.
Original exercises. Predict each result before you run the examples.
"""

rate = 3


# 1. Global name (a name defined outside a function)
def shipping_cost(boxes):
    """Return the cost for a nonnegative integer number of boxes.
    Each box costs the current module rate. Do not hard-code the price.

    >>> shipping_cost(4)
    12
    >>> shipping_cost(0)
    0
    """
    pass


# 2. Local name (a name inside one function call)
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


# 3. Calling another function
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
