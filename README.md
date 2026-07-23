# American Whiskey Distilleries

A structured, sourced dataset of American whiskey distilleries spanning from the
18th century to the present — historic operations that shaped bourbon and rye,
Prohibition-era survivors, the major industrial producers of today, and a
sample of the modern craft-distilling boom.

## What's in it

`american_whiskey_distilleries.csv` / `.json` — 159 entries across all 50 states with:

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

`build_dataset.py` — the script that generates the CSV/JSON from the underlying
data. Editing distillery entries happens here; re-run `python3 build_dataset.py`
to regenerate the output files.

## Scope and honest limitations

**This is not, and cannot be, a complete census.** A few things make a truly
exhaustive list of "every whiskey distillery in America, ever" impractical:

- **Pre-Prohibition scale.** Pennsylvania alone had an estimated 3,600
  distilleries by 1810, most of them small farm operations with no surviving
  records. The same was true across Appalachia and the Midwest. This dataset
  includes the pre-Prohibition operations that are well-documented and
  historically significant (the six distilleries permitted to sell existing
  stock during Prohibition, the Monongahela rye pioneers, the predecessors of
  today's major Kentucky brands) rather than attempting to enumerate every
  farm still that ever existed.
- **The craft boom.** The number of licensed craft distilleries in the US has
  gone from a handful in the 1990s to well over 2,000 today, and new ones
  open (and close) constantly. There is no single, complete, publicly
  queryable government dataset of these that this project had access to — the
  closest thing (TTB permit and label-approval records) isn't structured for
  bulk research use. The craft entries here come primarily from
  ["The Complete List of American Whiskey Distilleries & Brands"](https://recenteats.blogspot.com/p/the-complete-list-of-american-whiskey.html),
  a well-regarded independent catalog — but that source itself stopped being
  updated in **May 2017**, so it reflects a snapshot, not the current
  landscape. A handful of newer (post-2017) distilleries were added from
  other sourcing where noted.
- **All 50 states are now represented**, largely thanks to a second source,
  [VinePair's "Oldest Distillery in Every State"](https://vinepair.com/articles/america-oldest-distillery-every-state/)
  (2023), which cross-checks the "oldest continuously active" distillery
  per state. That source is more recent than the 2017 craft-distillery list,
  so entries citing it can be treated as confirmed-active as of late 2023.

### Status verification

Since the primary craft-distillery source dates to 2017, a spot-check pass
was run against 7 of the smaller/lesser-known entries pulled from that list
(Rock Town Distillery, Hamilton Distillers, Litchfield Distillery, ASW
Distillery, Union Horse Distilling, Atelier Vie, and Painted Stave Distilling)
by searching for current operating status. All 7 were confirmed still open
as of 2025–2026. That's a reasonably encouraging sign for the entries
included here, but it was a sample, not a full audit — the entries pulled
from the 2017 list were also chosen selectively (more established-sounding
operations over one-line "we plan to release a whiskey someday" listings),
which likely biases the sample toward survivors. Two entries in this dataset
are already marked `Closed` based on direct evidence found during research
(Rich Grain Distilling, MS; Willow Springs Distilling Co., NE), and others
almost certainly exist among the ~70 unverified 2017-sourced entries.

In short: treat this as a strong, sourced starting point — especially solid
for Kentucky/Tennessee history and the major current producers — not a
verified real-time directory. Contributions and corrections are exactly how
a project like this gets more complete over time.

## Sources

- [Sku's Recent Eats: The Complete List of American Whiskey Distilleries & Brands](https://recenteats.blogspot.com/p/the-complete-list-of-american-whiskey.html) (as of May 2017)
- [VinePair: The Oldest Distillery in Every State](https://vinepair.com/articles/america-oldest-distillery-every-state/) (2023)
- [Wikipedia: Stitzel–Weller Distillery](https://en.wikipedia.org/wiki/Stitzel%E2%80%93Weller_Distillery), [Early Times](https://en.wikipedia.org/wiki/Early_Times), [Atherton Whiskey](https://en.wikipedia.org/wiki/Atherton_Whiskey), [A. Smith Bowman Distillery](https://en.wikipedia.org/wiki/A._Smith_Bowman_Distillery), [Garrison Brothers Distillery](https://en.wikipedia.org/wiki/Garrison_Brothers_Distillery), [Kings County Distillery](https://en.wikipedia.org/wiki/Kings_County_Distillery), [High West Distillery](https://en.wikipedia.org/wiki/High_West_Distillery), [Westland Distillery](https://en.wikipedia.org/wiki/Westland_Distillery), [WhistlePig](https://en.wikipedia.org/wiki/WhistlePig)
- [Tennessee Encyclopedia: Historic Distilleries](https://tennesseeencyclopedia.net/entries/historic-distilleries/), [George Dickel Distillery](https://tennesseeencyclopedia.net/entries/george-dickel-distillery/)
- [Whisky Advocate: Pennsylvania's Lost Legacy](https://whiskyadvocate.com/Pennsylvania-s-Lost-Legacy)
- [WHYY: Pennsylvania rye whiskey's making a comeback](https://whyy.org/articles/pennsylvania-rye-whiskey-history-distilleries-prohibition/)
- Individual distillery and regional sources cited inline in `notes` where relevant.

## Roadmap ideas

- Run a full status-verification pass on the remaining ~70 entries sourced
  from the 2017 list (only 7 have been individually spot-checked so far).
- Add a verification pass on distilleries flagged `c.` (approximate founding year).
- Consider a lightweight browsing/filter tool (like a sibling project) on top
  of this data.
