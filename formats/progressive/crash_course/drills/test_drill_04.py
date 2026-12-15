from drill_04_timestamps_ttl import TimedStore


def test_set_get():
    s = TimedStore()
    s.set(1, "a", "x")
    assert s.get(2, "a") == "x"
    assert s.get(3, "missing") is None


def test_overwrite():
    s = TimedStore()
    s.set(1, "a", "x")
    s.set(2, "a", "y")
    assert s.get(3, "a") == "y"


def test_ttl_boundary_is_exclusive():
    s = TimedStore()
    s.set(10, "a", "x", ttl=5)
    assert s.get(14, "a") == "x"
    assert s.get(15, "a") is None


def test_overwrite_without_ttl_clears_ttl():
    s = TimedStore()
    s.set(10, "a", "x", ttl=5)
    s.set(12, "a", "y")
    assert s.get(100, "a") == "y"


def test_overwrite_with_new_ttl():
    s = TimedStore()
    s.set(10, "a", "x")
    s.set(12, "a", "y", ttl=3)
    assert s.get(14, "a") == "y"
    assert s.get(15, "a") is None


def test_delete_live():
    s = TimedStore()
    s.set(1, "a", "x")
    assert s.delete(2, "a") is True
    assert s.get(3, "a") is None
    assert s.delete(4, "a") is False


def test_delete_expired_returns_false():
    s = TimedStore()
    s.set(1, "a", "x", ttl=2)
    assert s.delete(3, "a") is False


def test_delete_missing():
    assert TimedStore().delete(1, "nope") is False


def test_scan_sorted_format_and_prefix():
    s = TimedStore()
    s.set(1, "user:b", "2")
    s.set(2, "user:a", "1")
    s.set(3, "admin", "0")
    assert s.scan(4, "user:") == ["user:a(1)", "user:b(2)"]


def test_scan_skips_expired_and_deleted():
    s = TimedStore()
    s.set(1, "k1", "a", ttl=3)
    s.set(2, "k2", "b")
    s.set(3, "k3", "c")
    s.delete(4, "k3")
    assert s.scan(5, "k") == ["k2(b)"]


def test_scan_empty():
    assert TimedStore().scan(1, "") == []


def test_get_at_history():
    s = TimedStore()
    s.set(10, "a", "x")
    s.set(20, "a", "y")
    assert s.get_at(30, "a", 5) is None
    assert s.get_at(31, "a", 10) == "x"
    assert s.get_at(32, "a", 19) == "x"
    assert s.get_at(33, "a", 20) == "y"


def test_get_at_respects_ttl():
    s = TimedStore()
    s.set(10, "a", "x", ttl=5)
    assert s.get_at(50, "a", 14) == "x"
    assert s.get_at(51, "a", 15) is None


def test_get_at_respects_delete():
    s = TimedStore()
    s.set(10, "a", "x")
    s.delete(20, "a")
    s.set(30, "a", "z")
    assert s.get_at(40, "a", 15) == "x"
    assert s.get_at(41, "a", 25) is None
    assert s.get_at(42, "a", 30) == "z"


def test_get_at_ttl_then_overwrite():
    s = TimedStore()
    s.set(10, "a", "x", ttl=100)
    s.set(20, "a", "y", ttl=5)
    assert s.get_at(50, "a", 15) == "x"
    assert s.get_at(51, "a", 24) == "y"
    assert s.get_at(52, "a", 25) is None      # y expired; x does NOT come back


def test_get_at_unknown_key():
    assert TimedStore().get_at(5, "nope", 1) is None
