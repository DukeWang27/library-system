class LibraryError(Exception):
    pass

class AlreadyCheckedOut(LibraryError):
    pass

class NotCheckedOut(LibraryError):
    pass

class ItemNotFound(LibraryError):
    pass