from drill_01_rank_and_format import top_n, top_n_by_name_desc

SIZES = {
    "/dir/a.txt": 10,
    "/dir/b.txt": 20,
    "/dir/c.txt": 20,
    "/other/d.txt": 30,
    "/dir/sub/e.txt": 5,
}


def test_basic_prefix_and_order():
    assert top_n(SIZES, "/dir/", 2) == ["/dir/b.txt(20)", "/dir/c.txt(20)"]


def test_tie_broken_by_name_ascending():
    assert top_n({"z": 1, "a": 1, "m": 1}, "", 3) == ["a(1)", "m(1)", "z(1)"]


def test_includes_nested_paths():
    assert top_n(SIZES, "/dir/", 10) == [
        "/dir/b.txt(20)", "/dir/c.txt(20)", "/dir/a.txt(10)", "/dir/sub/e.txt(5)"
    ]


def test_empty_prefix_matches_all():
    assert top_n(SIZES, "", 1) == ["/other/d.txt(30)"]


def test_no_match_returns_empty_list():
    assert top_n(SIZES, "/nope", 3) == []


def test_n_zero_and_negative():
    assert top_n(SIZES, "", 0) == []
    assert top_n(SIZES, "", -1) == []


def test_n_larger_than_matches():
    assert len(top_n(SIZES, "/other", 100)) == 1


def test_returns_list_of_str():
    result = top_n(SIZES, "/dir/a", 1)
    assert isinstance(result, list)
    assert result == ["/dir/a.txt(10)"]
    assert isinstance(result[0], str)


def test_lexicographic_not_numeric_names():
    # "file10" < "file2" lexicographically
    assert top_n({"file2": 1, "file10": 1}, "file", 2) == ["file10(1)", "file2(1)"]


def test_prefix_is_prefix_not_substring():
    assert top_n({"abc": 1, "xabc": 2}, "abc", 5) == ["abc(1)"]


def test_does_not_mutate_input():
    data = dict(SIZES)
    top_n(data, "/dir", 2)
    assert data == SIZES


def test_empty_dict():
    assert top_n({}, "", 3) == []


def test_desc_name_tiebreak():
    assert top_n_by_name_desc({"a": 5, "b": 1, "c": 1, "d": 9}, 3) == ["c(1)", "b(1)", "a(5)"]


def test_desc_name_tiebreak_all_equal():
    assert top_n_by_name_desc({"a": 0, "c": 0, "b": 0}, 5) == ["c(0)", "b(0)", "a(0)"]
