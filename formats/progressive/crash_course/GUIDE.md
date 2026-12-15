# Crash Course: Progressive CodeSignal OAs (Ramp-style)

This guide assumes you know basic Python but have never done this kind of assessment. Work through it once properly, then a second time as a quick review before the real thing.

## How to use this

**Pass 1 (about 3–4 hours): learn it**
1. Read sections 1–4. Type the small snippets into a Python shell as you go.
2. Do the drills in `drills/` in order. Each drill targets one skill the OA tests, and its tests are the "hidden tests".
   `python3 -m pytest formats/progressive/crash_course/drills/test_drill_01.py -q`
   Don't look anything up until a test fails. Then read the failing test name, because it tells you which rule you missed.
3. Read section 5 (the worked example) next to `worked_example/bank_system.py`. Before reading each level's solution, try to predict how you'd change the code.
4. Run a full timed mock: tell Claude `new session ramp-style <domain>` (see `CLAUDE.md`).

**Pass 2 (about 2 hours, a day or two before the OA): get fast**
1. Reread sections 6–8 (checklists, traps, game plan). It takes 15 minutes.
2. Delete your drill solutions and redo them against the clock: about 10 minutes each.
3. Do one more timed mock in a different domain than your first.

---

## 1. What you're walking into

- **Platform:** CodeSignal. Your camera is on and you can't pause once you start. The time limit is usually around 90 minutes, but check your invite for the exact number.
- **Shape:** one problem split into **4 levels**. Level 1 is a simple system. Each later level adds features **to the same class**. You don't start fresh at any point.
- **Grading:** automated hidden tests call your methods and compare the return values **exactly**. The scoring is based on how many tests you pass, and later levels are usually worth more. On many versions a level unlocks only after the previous one passes, so read the instructions screen carefully.
- **What's actually hard:** the algorithms are easy (dicts, sorting, the occasional binary search). The real test is whether:
  - your state stays consistent as features pile up
  - you catch the edge cases
  - you match the output format character for character
  - you design Level 1 in a way that doesn't need a rewrite in Level 3
- **Commonly reported Ramp variants:** cloud storage (files, users, capacity, backup), in-memory database (records with fields, timestamps, TTL, backups), and bank system (accounts, transfers, payments, merges). They all follow the same pattern, which is what this guide teaches.

**The mental model:** you're building a **tiny in-memory backend**. The class is the server, the dicts inside it are the database, and each method is an API endpoint.

---

## 2. The core idea: state design

### 2.1 The shape of every method
Every public method follows the same three steps:

```python
def some_operation(self, ...):
    # 1. VALIDATE: check every failure condition. Return None/False early.
    #    Do NOT change any state in this step.
    # 2. MUTATE: now that you know it will succeed, change the state.
    # 3. RETURN: exactly the type and format the spec asks for.
```

The most common bug in these OAs is **half-applied mutations**: you subtract from account A, then discover that account B doesn't exist, return None, and leave A's money gone. Validate everything first, then mutate.

### 2.2 Source of truth vs derived state
- **Source of truth:** the data that *defines* the system, such as `files: {name: size}`.
- **Derived state:** anything you could recompute from the source of truth but store for speed or convenience, such as `used_space[user]`, `files_owned_by[user]`, or `total_outgoing`.

**Every piece of derived state is a promise you have to keep in every method.** When you add a derived field, write a short comment listing the methods that must update it. Before you submit a level, go through the list.

> Example from the Ramp cloud-storage problem: `used[user]` is derived from the sizes of the files that user owns. If `delete_file` forgets to subtract from `used[owner]`, `add_file_by` later rejects files it should accept. No single method is visibly wrong, yet the numbers drift apart. Hidden tests catch this by running a long sequence of operations and then checking a number.

A quick sanity rule is to prefer **fewer copies of the truth**. If a value is cheap to recompute (for example `sum(sizes)` over a user's files), you can compute it on demand instead of storing it, as long as the data is small. OA data is almost always small.

### 2.3 One internal path
When a later level adds a variant of an earlier operation (`add_file` vs `add_file_by(user, ...)`), **don't copy-paste the logic**. Write one private method and make both public methods thin wrappers around it:

```python
def add_file(self, name, size):
    return self._add(ADMIN, name, size) is not None   # L1 API, unchanged

def add_file_by(self, user, name, size):
    return self._add(user, name, size)                # L3 API
```

If you have two copies, you'll fix a bug in one and forget the other. A common trick is to seed an `"admin"` user with `float("inf")` capacity in `__init__`, so Level 1 operations fit the Level 3 model automatically.

### 2.4 Objects vs parallel dicts
There are two ways to store per-entity state:

```python
# (a) parallel dicts: fast to write, but easy to forget one when deleting
self.capacity = {}; self.used = {}; self.owned = {}

# (b) one small class per entity: every new level just adds a field
class User:
    def __init__(self, uid, capacity):
        self.id, self.capacity, self.used, self.files = uid, capacity, 0, set()
self.users: dict[str, User] = {}
```

**Use (b) for anything that has more than one field.** When you delete or merge, a single `del self.users[uid]` removes everything, so no orphaned dict entries are left behind.

---

## 3. The Python toolkit (only what you need)

### Dicts: your main data structure
```python
d = {}
d["k"] = 1
d.get("missing")          # None, no KeyError
d.get("missing", 0)       # default
"k" in d                  # membership, O(1)
d.pop("k", None)          # remove and return, no KeyError if missing
d.setdefault("u", []).append(x)   # create the list if absent, then append
for k, v in d.items(): ...
```
**Warning:** don't add or delete keys in a dict while you're iterating over it. Iterate over `list(d.items())` instead.

### Sets: for "who owns what" and "has X already"
```python
s = set(); s.add(x); s.discard(x)   # discard doesn't error if missing; remove does
```

### Sorting: the Level 2 skill
```python
items = [("b", 20), ("a", 20), ("c", 30)]

# size DESC, then name ASC: negate the number
sorted(items, key=lambda p: (-p[1], p[0]))        # [c, a, b]

# size ASC, then name DESC: you can't negate a string, so sort twice.
# Python's sort is STABLE: sort by the secondary key first, then the primary.
tmp = sorted(items, key=lambda p: p[0], reverse=True)
sorted(tmp, key=lambda p: p[1])
```
Strings compare **lexicographically**: `"file10" < "file2"` is True. Tests like to check exactly this.

### Output formatting: where most points get lost
```python
f"{name}({size})"            # "file2(20)", with no space before "("
[f"{n}({s})" for n, s in top]  # a list of strings, NOT tuples
", ".join(parts)             # when the spec wants ONE string
```
Read the spec's example output and copy its format **character by character**. Check whether it returns a list or a string, and whether the separator is `", "` or `","`.

### None vs False vs "" vs []
The spec says which one to return, and tests compare with `is`/`==`, so `None != False != []`. If the spec says "returns None if the file doesn't exist", then returning `False` fails the test.
Also watch for `if size:`, which is False when `size == 0`. Use `if size is None:` when a 0 value is valid.

### Copying: the Level 4 trap
```python
a = [1, 2]
b = a              # SAME list. Mutating b mutates a. This is aliasing.
b = list(a)        # new list (shallow copy)
b = dict(d)        # new dict (shallow copy)
import copy
b = copy.deepcopy(d)  # copies nested structures too, e.g. {user: {file: size}}
```
Rule: a **backup** must be a copy made at backup time, and a **restore** must also make a copy. Otherwise, the next change after restoring silently rewrites the backup. Drill 3 tests exactly this.

### Binary search: "what was the value at time T?"
```python
from bisect import bisect_right
times = [10, 20, 30]           # sorted event times
vals  = ["a", "b", "c"]
i = bisect_right(times, 25) - 1   # index of the last time <= 25, so 1
vals[i] if i >= 0 else None       # "b"
```
Timestamps in these OAs only increase, so appending to a list keeps it sorted for free.

### Integer math
- Percentages: `amount * 2 // 100` (floor). Use it unless the spec says to round.
- `round(2.5) == 2` in Python (banker's rounding). If the spec says "round", check its example.
- `float("inf")` works as an "unlimited" capacity.

### Queues
```python
from collections import deque
q = deque(); q.append(x); q.popleft()   # O(1) at both ends. list.pop(0) is O(n).
```

---

## 4. The four level archetypes

Almost every progressive OA is built from these, in roughly this order.

### Level 1: CRUD on a dict
Add, get, and delete keyed records. Failures return None/False.
- Design for later levels **now**: use a class, a `dict` from id to a record object, and private helpers.
- Keys that look like paths (`/dir/a.txt`) are **just strings**. Don't build a tree unless a level explicitly asks for directory operations.

### Level 2: Query and rank
"Return the top N matching X, sorted by A desc then B asc, formatted as `..`."
- Pattern: **filter → sort → slice → format**, each as one line.
- Edge cases: no matches (`[]`), n bigger than the number of matches, ties, an empty prefix.
- A full sort is fine. You don't need a heap for OA-sized data.

### Level 3: A new entity plus constraints
Users/accounts with capacity or balance limits, ownership, and merges.
- Add the entity as a class. Tag each record with its owner (`record.owner = uid`).
- Check the constraint in the **validate** step, before mutating.
- Go back and update Level 1 methods that now affect derived state (for example, delete must refund the owner's used space).
- **Merge checklist.** When merging B into A, move *every* piece of state that references B:
  - [ ] numeric totals (capacity, balance, counters)
  - [ ] owned records, and each record's `owner` tag
  - [ ] pending or scheduled items that belong to B
  - [ ] history entries, if a later level needs them
  - [ ] B's backup, which usually gets deleted along with B. Check the spec.
  - [ ] finally, delete B itself
  - [ ] invalid cases: A == B, A or B missing

### Level 4: Time and history
It usually takes one of three forms, and sometimes combines them:

**(a) Snapshots (backup/restore)**
- Backup means storing a **copy** of the entity's current state.
- Restore means **clear, then rebuild**: remove the current state, including any derived counters, then add the backed-up items back one at a time through your normal internal path. This keeps derived state correct automatically, and it's also where conflicts show up ("skip if the name is now owned by someone else").
- Restore usually changes contents but **not** limits (capacity stays the same). Read the spec.

**(b) Timestamps and TTL**
- Often *every* method gets a `timestamp` first parameter, sometimes starting at Level 1.
- TTL: store `expires_at = timestamp + ttl` and treat a record as live when `now < expires_at`. The boundary is usually exclusive, so check the spec's example.
- Expired records act as if they don't exist: in get, in scans, and when deciding whether a delete "succeeds".
- **Snapshots plus TTL** (a reported in-memory-DB twist): when you back up, store the *remaining* TTL (`expires_at - backup_time`). When you restore at time T2, the new expiry is `T2 + remaining`. Storing the absolute expiry would make restored data expire too early.

**(c) Point-in-time queries (`get_at(time)`) and scheduled events**
- Keep a per-entity history list of `(time, value)`, appended on every change. Answer queries with `bisect`.
- For scheduled events ("cashback arrives 24h after payment"), keep a queue of `(due_time, event)` and **process every due event at the start of every public method**. Events due at time T fire *before* the operation at time T.

---

## 5. Worked example: Bank System, all 4 levels

Full solution: `worked_example/bank_system.py`. Tests: `worked_example/test_bank_system.py`.

For each level, read the spec first and sketch your own design before reading the notes.

### Level 1 spec
All methods take `timestamp` first.
- `create_account(ts, account_id) -> bool`: False if the account already exists.
- `deposit(ts, account_id, amount) -> int | None`: the new balance, or None if the account doesn't exist.
- `transfer(ts, source_id, target_id, amount) -> int | None`: the source's new balance. None if either account is missing, source == target, or funds are insufficient.

**Design notes:** make an `Account` class right away, even though all it has now is `balance`. `transfer` checks all four failure conditions *before* touching either balance.

### Level 2 spec
- `top_spenders(ts, n) -> list[str]`: accounts ranked by total outgoing money (transfers sent + payments, from L3) descending, ties by id ascending, formatted `"acc1(40)"`.

**Design notes:** this adds one derived field, `Account.outgoing`. Its **promise list** is transfer (and later pay and merge). The query is filter → sort → slice → format. Incoming transfers don't count, and there's a test for exactly that.

### Level 3 spec
- `pay(ts, account_id, amount) -> str | None`: withdraws the amount and returns a payment id `"payment1"`, `"payment2"`, …, numbered globally across all accounts. 2% cashback (floored) is credited exactly 24h (86,400,000 ms) later.
- `get_payment_status(ts, account_id, payment_id) -> str | None`: `"IN_PROGRESS"` or `"CASHBACK_RECEIVED"`. None if the account doesn't exist or the payment doesn't belong to it.

**Design notes:**
- This is the **scheduled events** archetype. A deque of `(due, payment_id)` stays sorted because time only increases.
- `_process_due(ts)` is the first line of *every* public method, including L1's methods, so go back and add it to them.
- The payment counter is global state on the system, not per account.

### Level 4 spec
- `merge_accounts(ts, id1, id2) -> bool`: moves everything from id2 into id1, then deletes id2. False if the ids are equal or either is missing.
- `get_balance(ts, account_id, time_at) -> int | None`: the account's balance at `time_at`. None if the account doesn't exist now or didn't exist yet at `time_at`.

**Design notes:**
- Merge follows the **merge checklist** from section 4: balance, outgoing, payment ownership (so id2's *pending* cashback lands in id1), a history entry, then delete id2.
- `get_balance` needs history, which means adding `record(ts)` after **every** balance change in L1–L3. That's why L4 is painful if L1 scattered balance updates everywhere. With `Account` as a class, it's one method called in a few places.
- Subtle point: the cashback history entry is recorded at the **due** time, not at the time of the call that happened to trigger processing. The last test in the file checks this.

**What would a Level 5 break?** A likely next level is "undo the last N operations" or "transactions with rollback". This design mutates in place and keeps no operation log, so rollback would need either a command log with inverse operations or snapshot-per-operation. Asking this question about your own code is how you anticipate the next level.

---

## 6. Edge-case checklist (run through it before every submit)

- [ ] Duplicate create/add returns the failure value and **doesn't change** the existing record
- [ ] Operations on missing ids return exactly the specified failure value (None vs False)
- [ ] Self-referential operations: transfer or merge from X to X
- [ ] A value of 0 (size 0, amount 0), which could trip an `if x:` check
- [ ] Exact limit boundaries: `used + size == capacity` should be allowed (usually `>` is the failure, not `>=`)
- [ ] Top-N: no matches, n = 0, n larger than the number of matches, ties, empty prefix
- [ ] Lexicographic ordering with digits (`"file10" < "file2"`)
- [ ] Output format matches the spec example character for character
- [ ] Delete, then re-add the same id: it's a fresh record with no leftover state
- [ ] Every derived field is updated in every method listed in its promise list
- [ ] Earlier-level methods still behave the same after you change them (tests are cumulative)
- [ ] Time boundaries: expiry at exactly `ts + ttl`, events due at exactly now, `get_at` exactly at an event time
- [ ] Backup/restore: no aliasing, restore twice, restore with no backup, restore when a name conflicts

## 7. The traps (from real reports and common failures)

1. **Returning tuples when the spec says strings** (`("a", 1)` vs `"a(1)"`). This alone fails the whole Level 2.
2. **Hard-coding Level 1 shortcuts**, such as a bare `self.files = {name: size}` with no owner. Level 3 then forces a rewrite under time pressure.
3. **Forgetting to update old methods** when a new level adds derived state (for example, delete not refunding capacity).
4. **Mutating before validating**, which leaves operations half-applied on failure.
5. **Aliasing in backups**: `self.backup[u] = self.files[u]` stores a reference, not a copy.
6. **Iterating over a dict while deleting from it** raises `RuntimeError`.
7. **Merge that forgets a field**, like owner tags, pending events, or the second user's backup.
8. **Restore that touches limits** it shouldn't (capacity), or counts skipped conflicting items.
9. **Overthinking**: building a directory tree, a heap, or a trie when a dict and a sort pass every test.
10. **Rereading the spec too little.** Every sentence in a CodeSignal spec is there because a test checks it.

## 8. Game plan for OA day

**Before starting:** quiet room, camera working, a plain editor you're used to (CodeSignal's editor is basic), and a glass of water. You can't pause.

**Rough time budget for 90 minutes:** L1 about 10 min · L2 about 15 min · L3 about 25 min · L4 about 30 min · 10 min buffer.

**For each level:**
1. **Read the whole spec twice.** Underline return types and failure values.
2. **Before you code, take 1–2 minutes to write down:** the new state and where it lives, the derived fields and their promise lists, and which old methods change.
3. Code it with validate → mutate → return.
4. Go through the edge-case checklist (section 6) in your head.
5. Run the visible tests. When a test fails, **read its input and expected output carefully**. It's usually a spec sentence you skimmed.
6. Submit, then move on.

**If you're stuck on one failing test for more than 5 minutes,** move on if the platform allows it. Partial credit on the next level usually beats perfecting this one. Come back if you have time.

**Design move that pays off at every level:** a class per entity, `dict[id, Entity]` in the system, one private helper per core mutation, and all failure checks at the top of the method.
