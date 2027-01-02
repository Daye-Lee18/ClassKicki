"""Chapter 11 · E3 Q4 · 24-Hour Library.
Adapted from CS 61A Fall 2023 Midterm 2 Q3, p. 5.
https://cs61a.org/resources/fa23/mt2/61a-fa23-mt2.pdf#page=5
"""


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
