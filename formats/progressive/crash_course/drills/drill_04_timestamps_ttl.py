"""
Drill 4: Timestamps, TTL, and point-in-time queries   (the Level 4 time pattern)

Every method takes `timestamp` first. Timestamps are strictly increasing
across calls. Implement class TimedStore:

  set(timestamp: int, key: str, value: str, ttl: int | None = None) -> None
      Set key to value. With a ttl, the value is live for
      timestamp <= t < timestamp + ttl, and after that it's gone. Without a
      ttl it lives until overwritten or deleted. Overwriting replaces both
      the value and the ttl.

  get(timestamp: int, key: str) -> str | None
      The live value at `timestamp`, or None.

  delete(timestamp: int, key: str) -> bool
      True if the key had a live value (it's now deleted), else False.

  scan(timestamp: int, prefix: str) -> list[str]
      All live keys starting with prefix, sorted ascending, each formatted
      "key(value)".

  get_at(timestamp: int, key: str, at: int) -> str | None
      The value that was live at time `at` (at <= timestamp), taking into
      account every set, delete and TTL expiry that happened. None if
      nothing was live at that time.

Run:  python3 -m pytest formats/progressive/crash_course/drills/test_drill_04.py -q
"""


class TimedStore:
    def __init__(self):
        pass

    def set(self, timestamp: int, key: str, value: str, ttl: int | None = None) -> None:
        raise NotImplementedError

    def get(self, timestamp: int, key: str) -> str | None:
        raise NotImplementedError

    def delete(self, timestamp: int, key: str) -> bool:
        raise NotImplementedError

    def scan(self, timestamp: int, prefix: str) -> list[str]:
        raise NotImplementedError

    def get_at(self, timestamp: int, key: str, at: int) -> str | None:
        raise NotImplementedError
