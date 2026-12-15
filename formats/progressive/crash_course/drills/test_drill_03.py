from drill_03_snapshots import Notebook


def test_add_returns_count():
    n = Notebook()
    assert n.add_note("u", "a") == 1
    assert n.add_note("u", "b") == 2
    assert n.add_note("v", "x") == 1


def test_notes_order_and_empty():
    n = Notebook()
    n.add_note("u", "a")
    n.add_note("u", "b")
    assert n.notes("u") == ["a", "b"]
    assert n.notes("ghost") == []


def test_returned_list_is_a_copy():
    n = Notebook()
    n.add_note("u", "a")
    got = n.notes("u")
    got.append("HACK")
    assert n.notes("u") == ["a"]


def test_backup_returns_count():
    n = Notebook()
    n.add_note("u", "a")
    n.add_note("u", "b")
    assert n.backup("u") == 2


def test_backup_empty_user():
    n = Notebook()
    assert n.backup("u") == 0


def test_restore_after_more_adds():
    n = Notebook()
    n.add_note("u", "a")
    n.backup("u")
    n.add_note("u", "b")
    assert n.restore("u") == 1
    assert n.notes("u") == ["a"]


def test_backup_not_aliased_to_live_notes():
    n = Notebook()
    n.add_note("u", "a")
    n.backup("u")
    n.add_note("u", "b")
    n.add_note("u", "c")
    n.restore("u")
    assert n.notes("u") == ["a"]


def test_restore_twice_backup_not_consumed_or_aliased():
    n = Notebook()
    n.add_note("u", "a")
    n.backup("u")
    n.restore("u")
    n.add_note("u", "b")          # must NOT leak into the backup
    assert n.restore("u") == 1
    assert n.notes("u") == ["a"]


def test_restore_without_backup_wipes():
    n = Notebook()
    n.add_note("u", "a")
    assert n.restore("u") == 0
    assert n.notes("u") == []
    assert n.add_note("u", "b") == 1


def test_backup_overwrites_previous():
    n = Notebook()
    n.add_note("u", "a")
    n.backup("u")
    n.add_note("u", "b")
    n.backup("u")
    n.add_note("u", "c")
    assert n.restore("u") == 2
    assert n.notes("u") == ["a", "b"]


def test_backups_are_per_user():
    n = Notebook()
    n.add_note("u", "a")
    n.add_note("v", "x")
    n.backup("u")
    n.add_note("v", "y")
    assert n.restore("v") == 0
    assert n.notes("u") == ["a"]
    assert n.restore("u") == 1


def test_backup_of_empty_then_restore_wipes():
    n = Notebook()
    n.backup("u")
    n.add_note("u", "a")
    assert n.restore("u") == 0
    assert n.notes("u") == []


def test_count_after_restore_is_consistent():
    n = Notebook()
    n.add_note("u", "a")
    n.add_note("u", "b")
    n.backup("u")
    n.add_note("u", "c")
    n.restore("u")
    assert n.add_note("u", "d") == 3
