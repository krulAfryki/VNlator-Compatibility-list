# VNlator compatibility list

Which Windows visual novels work in [VNlator](https://github.com/krulAfryki/VNlator-Ludashi). Data only, no app code.

## Who reads, who writes
Every copy of the app newer than build 86 reads `tested.json` and `reports/` from branch `main`, without a login and at
most once an hour, and shows the result on each game in the library. (Older builds use the branch `compat-data` of the
main repository.)

Only the owner writes. On the owner's phone the app holds a fine-grained GitHub token for this repository alone
(permission "Contents: Read and write"). Marking a game, the results of a test run and the list editor each make one
commit that changes `tested.json`. Marks and test results on other phones stay on those phones; to suggest a
correction, open an issue.

## Files
- `tested.json`: the list. One entry per game.
- `reports/`: optional results of single test runs, added by hand by the owner.
- `check.py`: checks the format. Runs by itself on every push and pull request; by hand: `python3 check.py`.

## An entry
```json
{
 "title": "Ever17",
 "aliases": ["Ever17 -the out of infinity-"],
 "vndb": "v17",
 "status": "works",
 "movies": "works",
 "note": "One short sentence",
 "build": "82",
 "date": "2026-12-23"
}
```

| Field | Values |
|---|---|
| `title` | required; each title once |
| `aliases` | other names of the game (Japanese title, short names), up to 20 |
| `vndb` | VNDB id such as `v17`, or empty |
| `status` | `works`, `minor` (runs, something is wrong), `broken`, `untested` |
| `movies` | `works`, `broken`, `none` (the game has no movies), `unknown` |
| `note` | up to 300 characters |
| `build` | app build it was checked with, or empty |
| `date` | day of the check as `2026-12-23`, or empty |

Everything here is public: no names, e-mail addresses, folder paths or logs.
