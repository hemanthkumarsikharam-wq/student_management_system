class BookNotFoundError(Exception):
    pass


class BookAlreadyBorrowedError(Exception):
    pass


class MemberNotFoundError(Exception):
    pass


class BookNotBorrowedError(Exception):
    pass