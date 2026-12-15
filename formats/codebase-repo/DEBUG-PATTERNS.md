# Debug patterns (spoilers: read after your first attempt)

These are the categories repo-style assessments are usually built from. Each one has a symptom that points straight at it.

| Category | Symptom you'll see | Where to look |
|---|---|---|
| Route order | A static path like `/items/summary` returns "not found" or treats the word as an id | Router file: static routes must be registered before `/:param` routes |
| Pagination math | `total` is right but the items are the wrong slice; page 1 shows page 2 | `skip = (page - 1) * limit` for 1-based pages; check the last partial page |
| Partial writes | A rejected request still changed data | Validate everything first, then write; or roll back on failure |
| Unwrapped async / missing `next(err)` | A test **times out** instead of failing an assertion; "unhandled rejection" in the log | Express 4 needs `asyncHandler` (or try/catch + `next`) on every async route; also look for a missing `await` |
| Boundary operators | Works for most values, fails exactly at the threshold | Compare every "at least", "at most", "less than or equal" in the README with `<` vs `<=` in code, on both server and client |
| Effect dependencies | UI label changes but the data doesn't | `useEffect` dependency array missing a piece of state |
| Normalization | Lookups fail for different casing or whitespace | Trim/lower/upper on both the stored value and the query |
| Validation gaps | Bad input gives 500 or is accepted | Check type, integer-ness, range, required fields; map to 400 |
| Error mapping | Wrong status code (500 instead of 404/409) | Central error handler: cast errors, duplicate keys, custom errors |
| Missing buckets | Aggregations omit groups with zero items | Seed every expected key before filling |
| Ownership / auth | A user can read or change someone else's records | Every query that takes an id should also filter by the current user |
| Stale cache | Data doesn't change after a write, or every page returns the same result | Cache keys must include all query params; writes must invalidate |

## Habits that score points

- Read the failing test's expected value before reading the code.
- When one bug makes several unrelated-looking tests fail, fix it and rerun before chasing the rest.
- After every fix, rerun the **whole** suite: new levels of breakage hide behind old ones.
- Visible tests usually check the happy path; hidden tests check the README's boundaries and "must not" rules.
