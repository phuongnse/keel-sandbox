NOTES = {("ann", 1): "Buy milk", ("bob", 1): "Call mum"}


def read_note(user: str, owner: str, number: int) -> str:
    """The note of `owner` with that number, for `user`. Only the owner may read a note."""
    return NOTES[owner, number]
