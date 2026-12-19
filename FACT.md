# Fact check: glacier-mass-balance (WGMS refresh, December 2026)

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks from `archive/fog-mass-balance.csv` and the 61 reference glaciers in the first table of `archive/wgms-reference-glaciers.html` (Columbia (2057) is FoG id 76): regional-mean annual balance 2023 -1.228, 2024 -1.113, 2025 -1.090, 2022 -1.067, 2019 -0.987 (the five lowest of 1957-2025); positive years only 1964, 1965, 1983, 1987; cumulative from 1957: 2000 -12.42, 2023 -29.42, 2025 -31.62; decade means 1970s -0.23, 1990s -0.49, 2016-2025 -0.94; simple (unweighted) mean cumulative to 2025 -34.24. The old EPA series (`archive/glaciers_fig-1.csv`) has -29.738 for 2023.

Claims not in the data: WGMS's averaging method (Global Glacier Change Bulletin); the licence wording (FoG readme: "Open access under the requirement of correct citation").
