"""
Drill 2: Two entities, derived state that must stay in sync   (the Level 3 pattern)

A library lends books to users. Implement class Library:

  add_book(book_id: str, copies: int) -> bool
      Add a book with `copies` total copies. False if book_id already exists.

  borrow(user_id: str, book_id: str) -> bool
      User borrows one copy. False if the book doesn't exist, has no copies
      available, or the user already holds a copy of this book.
      Users don't need to be registered; any user_id is valid.

  return_book(user_id: str, book_id: str) -> bool
      False if the user doesn't currently hold this book.

  available(book_id: str) -> int | None
      Copies currently on the shelf. None if the book doesn't exist.

  borrowed_by(user_id: str) -> list[str]
      Book ids this user currently holds, sorted ascending. [] if none.

  remove_book(book_id: str) -> int | None
      Remove the book entirely. Anyone holding it no longer holds it.
      Returns how many copies were checked out at the moment of removal.
      None if the book doesn't exist. After removal, the same book_id can
      be added again as a brand-new book.

Run:  python3 -m pytest formats/progressive/crash_course/drills/test_drill_02.py -q
"""


class Library:
    def __init__(self):
        pass

    def add_book(self, book_id: str, copies: int) -> bool:
        raise NotImplementedError

    def borrow(self, user_id: str, book_id: str) -> bool:
        raise NotImplementedError

    def return_book(self, user_id: str, book_id: str) -> bool:
        raise NotImplementedError

    def available(self, book_id: str) -> int | None:
        raise NotImplementedError

    def borrowed_by(self, user_id: str) -> list[str]:
        raise NotImplementedError

    def remove_book(self, book_id: str) -> int | None:
        raise NotImplementedError
