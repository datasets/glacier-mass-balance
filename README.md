The world's reference glaciers have thinned by the equivalent of about 32 metres of water since 1956, and 61% of that loss came after 2000. 2023 was the worst year since the series began in 1957. This dataset has the average annual and cumulative mass balance of the World Glacier Monitoring Service's 61 reference glaciers, glaciers around the world with long, continuous measurements, from 1956 to 2025, and each glacier's yearly balance.

## What stands out

- **32 metres of water lost.** From 1956 to 2025 the reference glaciers lost on average the equivalent of a 31.6-metre layer of water over their whole area; 19.2 metres of it since 2000.
- **The worst years are recent.** 2023 (-1.23 m), 2024 (-1.11 m), 2025 (-1.09 m), 2022 and 2019 are the five worst years since 1957, and seven of the ten worst came in 2016 or later. The glaciers have not gained mass in any year since 1987.
- **Loss has quadrupled.** The average loss was 0.23 m a year in the 1970s, 0.49 m in the 1990s and 0.94 m in 2016-2025.

## Data

- `data/glaciers.csv`: cumulative mass balance since 1956 and the number of glaciers measured each year, in the same three columns this dataset has always had.
- `data/reference-glaciers-annual.csv`: each year's mean annual balance, the cumulative balance, and the number of glaciers and regions measured.
- `data/reference-glacier-balances.csv`: the annual balance of each of the 61 reference glaciers, every year it was measured, with country and region.

Values are metres of water equivalent: the change in a glacier's average thickness, as if the ice gained or lost were water.

## Caveats

- **Averaged by region.** As in WGMS's Global Glacier Change Bulletin, each year's figure averages the reference glaciers within each region and then averages the regions, so the Alps and Scandinavia, with many glaciers, do not dominate. A simple average of all glaciers gives a loss about 2.6 metres larger by 2025.
- **A changing sample.** The number of glaciers measured grows from 12 in 1957 to about 60 since 2000, and the regions covered from 4 to 10; early years rest on few glaciers.
- **Reference glaciers only.** WGMS's page also lists former reference glaciers and shorter-record 'benchmark' glaciers; neither is included. Leviy Aktru (in the Altai) appears in both the current and former lists; it is counted as a current reference glacier, in the region WGMS gives it (Caucasus and Middle East).
- **This replaces the US EPA series.** Until December 2026 this dataset carried the EPA's version of the same indicator (to 2023), now discontinued; it is archived in `archive/glaciers_fig-1.csv`. The new figures, computed from the current WGMS database, are close to it (-29.4 metres to 2023, against the EPA's -29.7) but not identical.
- **Reference glaciers are a sample,** not all the world's glaciers; satellite-based estimates of total glacier mass loss are a different measure.

## Source and licence

WGMS (2026): [Fluctuations of Glaciers (FoG) Database](https://doi.org/10.5904/wgms-fog-2026-02-10), World Glacier Monitoring Service, Zurich, Switzerland, doi:10.5904/wgms-fog-2026-02-10, and WGMS's [list of reference glaciers](https://wgms.ch/products_ref_glaciers/), retrieved 19 December 2026. The mass balance table, the reference glaciers' records from the glacier table and the reference list are archived in `archive/` (the full release zip had SHA-256 `60e925b5ad7e319df6742790f02fa14b6012bea49a75b4c6a04b8f50ac30d612`).

WGMS terms: "Open access under the requirement of correct citation." Cite as: WGMS (2026): Fluctuations of Glaciers (FoG) Database. World Glacier Monitoring Service (WGMS), Zurich, Switzerland. https://doi.org/10.5904/wgms-fog-2026-02-10. The additional work in this package is released under the Open Data Commons Public Domain Dedication and License.

Changes made here: the 61 reference glaciers matched to their FoG records, annual balances averaged by region and then across regions, and summed from 1956.

## Upkeep

Frozen snapshot of the FoG release of 10 February 2026 (data to 2025). WGMS publishes a new release each year at a new address; `scripts/fetch.sh <release zip URL>` refreshes the archive and `python3 scripts/build.py` rebuilds `data/`.
