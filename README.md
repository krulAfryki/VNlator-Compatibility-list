# VNlator compatibility list

Which Windows visual novels work in [VNlator](https://github.com/krulAfryki/VNlator-Ludashi). Data only, no app code.

> **Status:** the app does not read this repository yet. Up to build 86 it uses the branch `compat-data` of the main
> repository, which this list was copied from on 2026-12-24.

## Files
- `tested.json`: the list. One entry per game.
- `reports/`: results of single test runs, one `.json` file each.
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
