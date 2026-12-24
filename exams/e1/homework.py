"""E1 Functions, loops and strings — student starter file

    python3 -m doctest -v homework.py  # Run the examples.
"""


# ── 1. We're Going Up (CS 61A fa25-mt1 Q4a) ──────────────────────
def fifty_evens(t):
    """Next function for 2, 4, 6, ..., 100: f(0) is the first term, f(last or non-term) is 0."""
    if t % 2 == 0 and t < 100:
        return t + 2
    return 0


def sum_sequence(f): # to reuse
    """Return the sum of the terms of the finite sequence described by next function f.

    >>> sum_sequence(fifty_evens)
    2550
    """
    # Write your code here.
    total = 0
    current = f(0) # [AI]

    while current != 0:
        total += current
        current = f(current) # function determins how to change the argument

    return total




# ── 2. Close Enough (CS 61A fa24-mt1 Q4) ─────────────────────────
def close(m, n):
    """Return whether m can be turned into n by inserting, removing, or changing exactly one digit.

    >>> close(3756, 3456) and close(3456, 346) and close(346, 3456) and close(456, 56)
    True
    >>> close(5, 5) or close(3456, 3546) or close(3456, 36) or close(34, 3456) or close(345, 456)
    False
    """
    # Write your code here.
    

    if m == n:
        return False
    
    else:
        if abs(len(str(m)) - len(str(n))) > 1:
            return False
        
        elif abs(len(str(m)) - len(str(n))) == 0:
            common = 0 # 위치 나중에 맞는지 확인
                
            for a, b in zip(*map(str, (m,n))): # [AI]
                # for i in len(range(list(a,b))): # No needed
                if a != b: 
                    common += 1

            return True if common == 1 else False
        else: # [AI]
            if len(str(m)) > len(str(n)):
                longer = str(m)
                shorter = str(n)
            else:
                longer = str(n)
                shorter = str(m)

            for i in range(len(longer)):
                if longer[:i] + longer[i+1:] == shorter: # 이 부분 외우기
                    return True

            return False # return False after all 'i'

                
# ── 3. Nearly Square (CS 61A sp24-mt1 Q3) ────────────────────────
def solve(b, c):
    """Return the largest x with x * (x + b) == c (given in the exam)."""
    return (b * b / 4 + c) ** 0.5 - b / 2


def near_square(n, k):
    """Return the largest integer <= n that equals a * b for positive 
    integers a, b with abs(a - b) <= k.

    >>> near_square(125, 0)
    121
    >>> near_square(120, 3)
    120
    >>> near_square(120, 1)
    110
    """
    # Write your code here.
    pass



# 4. Circular topping check (adapted from CS 61A Fall 2025 Midterm 2 Q6(b))
def compatible_toppings(pizza):
    """Return True if no mushroom slice touches a pineapple slice.

    The nonempty string pizza has one character per slice.
    "M" means mushroom, "P" means pineapple, and "_" (underscore) means no topping.
    A plain slice still occupies a position. The last and first slices are neighbors.

    >>> compatible_toppings("MP_")
    False
    >>> compatible_toppings("M__P")
    False
    >>> compatible_toppings("M_P_")
    True
    """
    # Write your code here.
    doubled = pizza * 2
    if "MP" not in doubled and "PM" not in doubled:
        return True
    return False
