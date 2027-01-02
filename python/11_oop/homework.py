"""Chapter 11 · Homework. Complete each task in order.
Keep existing examples. Write predictions in the comments.
"""


# H1 · Display a title · Medium
class Title:
    """Create a Title object storing a name. Make str(Title("Python")) return Python
    without printing inside the method.

    >>> str(Title("Python"))
    'Python'
    >>> print(Title("Data Science"))
    Data Science
    """

    def __init__(self, name):
        pass

    def __str__(self):
        pass


# H2 · Borrow once · Medium
class Copy:
    """Build a Copy with an available flag. A successful borrow returns the same
    object. A second borrow returns None.

    >>> book = Copy(); book.available
    True
    >>> book.borrow() is book, book.available
    (True, False)
    >>> book.borrow() is None
    True
    """

    def __init__(self):
        pass

    def borrow(self):
        pass


# H3 · Separate shelves · Medium
class Shelf:
    """Each Shelf starts empty. Adding a title to one shelf must leave another empty.
    Write the class and a check.

    >>> a = Shelf(); a.titles
    []
    >>> a.add("A"); a.titles
    ['A']

    Add your own doctest above this line.
    """

    def __init__(self):
        pass

    def add(self, name):
        pass


# H4 · Transfer stock · Hard
class Bin:
    """A Bin stores a nonnegative count. Move n positive units to another bin. Return
    False for insufficient stock or the same bin. Otherwise update both counts and
    return True.

    >>> a, b = Bin(4), Bin(0); a.move(b, 3)
    True
    >>> a.count, b.count
    (1, 3)
    >>> a.move(b, 2), a.move(a, 1)
    (False, False)
    >>> a.count, b.count
    (1, 3)
    """

    def __init__(self, count):
        pass

    def move(self, other, n):
        pass


# H5 · 24-Hour Library · Hard
# Adapted from CS 61A Fall 2023 Midterm 2 Q3, p. 5.
# https://cs61a.org/resources/fa23/mt2/61a-fa23-mt2.pdf#page=5
# 1. Record a successful loan and reject a duplicate.
# 2. Check out the same title at another library.
# 3. Return the first book. Check both libraries.
class Library:
    """Each library owns one Book per title. Titles are distinct strings.
    Start with an empty list named self.out for books on loan.
    Assume every requested title belongs to the library.
    On success, add the Book to self.out and return it without printing.
    If already out, print the warning below and return None.
    A returned book becomes available at its original library.

    >>> lib = Library(['A', 'B']); lib.out
    []
    >>> book = lib.checkout('A'); book.title, book.library is lib
    ('A', True)
    >>> lib.out == [book]
    True
    >>> lib.checkout('A') is None
    A is checked out
    True
    >>> other = Library(['A']); print(other.checkout('A'))
    A
    >>> book.bring_back(); lib.out
    []
    >>> print(lib.checkout('A'))
    A
    """

    def __init__(self, titles):
        pass

    def checkout(self, title):
        pass


class Book:
    """Complete both methods. The constructor is provided."""

    def __init__(self, title, library):
        self.title = title
        self.library = library

    def bring_back(self):
        """Remove this borrowed book from its library's out list. Return None."""
        pass

    def __str__(self):
        """Return the title as a string so print(book) displays the title."""
        pass


# Which object must change when a borrower returns a book? Why?
# Your answer:
