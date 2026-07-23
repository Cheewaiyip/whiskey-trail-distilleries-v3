# Whiskey Trail Distilleries — Kentucky, Tennessee & West Virginia

A structured, sourced dataset of whiskey distilleries in the heart of the
American whiskey trail — Kentucky, Tennessee, and West Virginia — spanning
from Prohibition-era history to today's producers.

**Scope note:** this project originally covered all 50 states (159 entries).
It has since been narrowed to focus specifically on this three-state region.
The full 50-state research is still preserved in `build_dataset.py` (see
"Widening scope back" below) — only the exported CSV/JSON are filtered.

## What's in it

`american_whiskey_distilleries.csv` / `.json` — 48 entries (40 Kentucky,
6 Tennessee, 2 West Virginia) with:

| Field | Description |
|---|---|
| `name` | Distillery name |
| `city`, `state` | Location |
| `founded` | Year founded (approximate years marked `c.`) |
| `status` | `Active`, `Closed`, `Historic Site` (museum, no longer producing at scale), or `Revived` (closed, later reopened) |
| `type` | Style(s) produced — bourbon, rye, single malt, corn whiskey, etc. |
| `parent_company` | Current owner, where applicable |
| `notable_brands` | Well-known brand names associated with the distillery |
| `notes` | Historical context |
| `source` | Where the entry was sourced from |

`build_dataset.py` — the script that generates the CSV/JSON. Editing
distillery entries happens here; re-run `python3 build_dataset.py` to
regenerate the output files.

### Kentucky (40)

Covers the major bourbon houses (Buffalo Trace, Heaven Hill, Jim Beam,
Barton 1792, Four Roses, Maker's Mark, Wild Turkey, Woodford Reserve),
the historic Prohibition-era medicinal-permit distilleries (Frankfort,
Schenley, Glenmore, A. Ph. Stitzel), revived historic sites (Old Taylor
/ Castle & Key, Old Pogue, Willett), and a wide sample of the modern
Kentucky craft scene (New Riff, Wilderness Trail, Peerless, Michter's,
MB Roland, and others).

### Tennessee (6)

Jack Daniel's and George Dickel (the two long-standing legal Tennessee
whiskey producers), plus modern entrants Nelson's Green Brier, Uncle
Nearest, Company Distilling, and the Nashville branch of Corsair.

### West Virginia (2)

Smooth Ambler Spirits and West Virginia Distilling Co.

## Scope and honest limitations

- The Kentucky craft-distillery entries lean on
  ["The Complete List of American Whiskey Distilleries & Brands"](https://recenteats.blogspot.com/p/the-complete-list-of-american-whiskey.html),
  which stopped being updated in **May 2017**. A spot-check of 7 similar
  entries elsewhere in the original 50-state dataset all came back
  confirmed-active as of 2025–2026, which is a reasonably good sign, but
  none of the Kentucky/Tennessee/West Virginia entries specifically have
  been individually re-verified yet — see Roadmap below.
- This is not a complete list even within these three states — it's a
  strong, sourced starting point covering the major producers and a
  representative sample of the craft scene, not a verified real-time
  directory of every licensed distillery.
- West Virginia coverage is thin (2 entries) since it isn't a major
  whiskey-producing state historically; both entries came from general
  sourcing rather than a dedicated craft-distillery list.

## Widening scope back

All 50 states' worth of research (159 entries) is still in `build_dataset.py`
— narrowing to Kentucky/Tennessee/West Virginia only changed what gets
written to the output files, not the underlying data. To restore the full
dataset, open `build_dataset.py` and either remove the `WHISKEY_TRAIL_STATES`
filter block or change the set to include the states you want, then re-run
`python3 build_dataset.py`.

## Sources

- [Sku's Recent Eats: The Complete List of American Whiskey Distilleries & Brands](https://recenteats.blogspot.com/p/the-complete-list-of-american-whiskey.html) (as of May 2017)
- [Wikipedia: Stitzel–Weller Distillery](https://en.wikipedia.org/wiki/Stitzel%E2%80%93Weller_Distillery), [Atherton Whiskey](https://en.wikipedia.org/wiki/Atherton_Whiskey)
- [Tennessee Encyclopedia: Historic Distilleries](https://tennesseeencyclopedia.net/entries/historic-distilleries/), [George Dickel Distillery](https://tennesseeencyclopedia.net/entries/george-dickel-distillery/)
- Individual distillery and regional sources cited inline in `notes` where relevant.

## Roadmap ideas

- Individually verify current operating status for all 40 Kentucky entries
  (only a general 2025–2026 spot-check of similar entries elsewhere has
  been done, not these specifically).
- Expand West Virginia coverage — 2 entries is thin even for a
  lower-volume whiskey state.
- Consider a lightweight browsing/filter tool (like a sibling project) on
  top of this data.
