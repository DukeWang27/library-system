class LibraryError(Exception):
    pass

class AlreadyCheckedOut(LibraryError):
    pass

class NotCheckedOut(LibraryError):
    pass