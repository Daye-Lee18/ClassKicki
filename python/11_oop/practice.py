"""Chapter 11 · Objects. E3 Q1 · Letter.
Adapted from CS 61A Spring 2023 Midterm 2 Q2(a), p. 4.
https://cs61a.org/resources/sp23/mt2/61a-sp23-mt2.pdf#page=4
"""


class Letter:
    """Store the original string in self.contents. Each letter starts unsent.
    First send: print the message below and mark this letter as sent.
    Return a new, unsent Letter containing the uppercase text.
    Later sends: print the warning below and return None.
    Check capitalization and punctuation. Different letters track their own status.

    >>> hi = Letter('Hello!'); hi.contents
    'Hello!'
    >>> reply = hi.send()
    Hello! has been sent.
    >>> isinstance(reply, Letter), reply.contents, hi.contents
    (True, 'HELLO!', 'Hello!')
    >>> hi.send() is None
    Hello! was already sent.
    True
    >>> reply.send()
    HELLO! has been sent.
    HELLO!
    >>> Letter('Hey').send().send()
    Hey has been sent.
    HEY has been sent.
    HEY
    """

    def __init__(self, contents):
        pass

    def send(self):
        pass

    def __repr__(self):
        """Given. Display a returned Letter using its text."""
        return self.contents
