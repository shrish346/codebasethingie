"""
Drill 3: Backup / restore without aliasing bugs   (the Level 4 snapshot pattern)

Implement class Notebook:

  add_note(user_id: str, text: str) -> int
      Append a note for the user. Returns the user's note count afterwards.

  notes(user_id: str) -> list[str]
      The user's notes in insertion order. [] if none.
      Callers may mutate the returned list; that must NOT affect the notebook.

  backup(user_id: str) -> int
      Snapshot the user's current notes, overwriting any previous backup
      for that user. Returns the number of notes backed up.

  restore(user_id: str) -> int
      Replace the user's notes with their latest backup. If the user has no
      backup, wipe their notes. Returns the note count after restoring.
      Restoring does NOT consume the backup: restoring twice gives the
      same result, even if notes were added in between.

Run:  python3 -m pytest formats/progressive/crash_course/drills/test_drill_03.py -q
"""


class Notebook:
    def __init__(self):
        pass

    def add_note(self, user_id: str, text: str) -> int:
        raise NotImplementedError

    def notes(self, user_id: str) -> list[str]:
        raise NotImplementedError

    def backup(self, user_id: str) -> int:
        raise NotImplementedError

    def restore(self, user_id: str) -> int:
        raise NotImplementedError
