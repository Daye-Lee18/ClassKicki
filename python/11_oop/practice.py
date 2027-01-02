"""Chapter 11 · Practice. Complete each task in order.
Keep existing examples. Write predictions in the comments.
"""


# P1 · One parcel · Easy
class Parcel:
    """Create a Parcel with an ID stored on the object. Parcel("A").code should give
    A.

    >>> Parcel("A").code
    'A'
    >>> Parcel("B").code
    'B'
    """

    def __init__(self, code):
        pass


# P2 · Two names · Easy
# After b = a, the code sets b.sent = True. What does a.sent show for an ordinary
# object?
# Your prediction and reason:


# P3 · Independent counts · Medium
class Scan:
    """Create a Scan object starting at zero. Each call to hit returns the updated
    count. A second scanner must start fresh.

    >>> a = Scan(); a.hit()
    1
    >>> a.hit(), Scan().hit()
    (2, 1)
    """

    def __init__(self):
        pass

    def hit(self):
        pass


# P4 · Send once · Medium
class Notice:
    """A new Notice starts unsent. Its send method returns True once and False on
    later attempts.

    >>> n = Notice(); n.send()
    True
    >>> n.send(), n.send()
    (False, False)
    >>> Notice().send()
    True
    """

    def __init__(self):
        pass

    def send(self):
        pass


# P5 · Return a new object · Hard
class Message:
    """Create a Message holding text. Its reply method returns a new Message with
    uppercase text. Keep the original unchanged even if the text is already
    uppercase. Add a test that fails if the method returns the original object for
    uppercase text.

    >>> m = Message("hi"); r = m.reply(); r.text
    'HI'
    >>> m.text, r is m
    ('hi', False)

    Add your own doctest above this line.
    """

    def __init__(self, text):
        pass

    def reply(self):
        pass


# P6 · Letter · Hard
# Adapted from CS 61A Spring 2023 Midterm 2 Q2(a), p. 4.
# https://cs61a.org/resources/sp23/mt2/61a-sp23-mt2.pdf#page=4
# 1. Store the text and initial status.
# 2. Send one letter and inspect the reply.
# 3. Send the original again. Then send the reply.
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
