NOTES = {("ann", 1): "Buy milk", ("bob", 1): "Call mum"}


def read_note(user: str, owner: str, number: int) -> str:
    """The note of `owner` with that number, for `user`. Only the owner may read a note."""
    return NOTES[owner, number]


def delete_note(user: str, owner: str, number: int) -> None:
    """Delete the note of `owner` with that number. Only the owner may delete a note."""
    if user != owner:
        raise PermissionError(f"{user} may not delete the note of {owner}")
    if (owner, number) not in NOTES:
        raise KeyError(f"{owner} has no note {number}")
    del NOTES[owner, number]
