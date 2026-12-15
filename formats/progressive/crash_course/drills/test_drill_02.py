from drill_02_derived_state import Library


def lib():
    l = Library()
    l.add_book("dune", 2)
    l.add_book("emma", 1)
    return l


def test_add_duplicate():
    l = lib()
    assert l.add_book("dune", 5) is False
    assert l.available("dune") == 2


def test_available_missing_is_none():
    assert lib().available("ghost") is None


def test_borrow_decrements():
    l = lib()
    assert l.borrow("u1", "dune") is True
    assert l.available("dune") == 1


def test_borrow_missing_book():
    assert lib().borrow("u1", "ghost") is False


def test_cannot_hold_two_copies():
    l = lib()
    assert l.borrow("u1", "dune") is True
    assert l.borrow("u1", "dune") is False
    assert l.available("dune") == 1


def test_no_copies_left():
    l = lib()
    assert l.borrow("u1", "emma") is True
    assert l.borrow("u2", "emma") is False
    assert l.available("emma") == 0


def test_return_restores_copy():
    l = lib()
    l.borrow("u1", "emma")
    assert l.return_book("u1", "emma") is True
    assert l.available("emma") == 1
    assert l.borrowed_by("u1") == []


def test_return_not_held():
    l = lib()
    assert l.return_book("u1", "dune") is False
    l.borrow("u2", "dune")
    assert l.return_book("u1", "dune") is False
    assert l.available("dune") == 1


def test_double_return_fails():
    l = lib()
    l.borrow("u1", "dune")
    assert l.return_book("u1", "dune") is True
    assert l.return_book("u1", "dune") is False
    assert l.available("dune") == 2


def test_borrowed_by_sorted():
    l = lib()
    l.add_book("aeneid", 1)
    l.borrow("u1", "emma")
    l.borrow("u1", "aeneid")
    l.borrow("u1", "dune")
    assert l.borrowed_by("u1") == ["aeneid", "dune", "emma"]


def test_borrowed_by_unknown_user():
    assert lib().borrowed_by("nobody") == []


def test_remove_book_returns_checked_out_count():
    l = lib()
    l.borrow("u1", "dune")
    l.borrow("u2", "dune")
    assert l.remove_book("dune") == 2
    assert l.available("dune") is None


def test_remove_book_clears_user_holdings():
    l = lib()
    l.borrow("u1", "dune")
    l.borrow("u1", "emma")
    l.remove_book("dune")
    assert l.borrowed_by("u1") == ["emma"]
    assert l.return_book("u1", "dune") is False


def test_remove_missing():
    assert lib().remove_book("ghost") is None


def test_readd_after_remove_is_fresh():
    l = lib()
    l.borrow("u1", "dune")
    l.remove_book("dune")
    assert l.add_book("dune", 1) is True
    assert l.available("dune") == 1
    assert l.borrowed_by("u1") == []
    assert l.borrow("u1", "dune") is True   # u1 no longer "holds" the old copy


def test_invariant_after_sequence():
    l = lib()
    for u in ["u1", "u2", "u3"]:
        l.borrow(u, "dune")               # u3 fails: both copies are out
    l.return_book("u1", "dune")
    l.borrow("u3", "dune")
    l.borrow("u3", "emma")
    l.return_book("u3", "emma")
    l.borrow("u2", "emma")
    assert l.available("dune") == 0
    assert l.available("emma") == 0
    assert l.borrowed_by("u1") == []
    assert l.borrowed_by("u2") == ["dune", "emma"]
    assert l.borrowed_by("u3") == ["dune"]
