"""
Drill 1: Filter -> sort on two keys -> slice -> format   (the Level 2 pattern)

Implement top_n(sizes, prefix, n):
  - sizes:  dict mapping name (str) -> size (int)
  - Consider only names that start with `prefix` ("" matches everything).
  - Sort by size DESCENDING, ties broken by name ASCENDING (lexicographic).
  - Return at most n results as strings formatted exactly "name(size)",
    e.g. ["b.txt(20)", "a.txt(10)"]. No spaces.
  - If nothing matches, or n <= 0, return [].
  - Must not modify `sizes`.

Also implement top_n_by_name_desc(sizes, n):
  - Same output format, but sort by size ASCENDING, ties by name DESCENDING.
  - (You can't negate a string. Figure out another way.)

Run:  python3 -m pytest formats/progressive/crash_course/drills/test_drill_01.py -q
"""


def top_n(sizes: dict[str, int], prefix: str, n: int) -> list[str]:
    raise NotImplementedError


def top_n_by_name_desc(sizes: dict[str, int], n: int) -> list[str]:
    raise NotImplementedError
