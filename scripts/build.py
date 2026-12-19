"""Build data/*.csv for glacier-mass-balance from the WGMS Fluctuations of Glaciers (FoG) database.

Inputs in archive/: fog-mass-balance.csv (FoG mass_balance table), fog-glacier.csv (FoG glacier table, reference
glaciers only) and wgms-reference-glaciers.html (WGMS's list of reference glaciers and their regions).

Method, as in WGMS's Global Glacier Change Bulletin: each year, average the annual mass balance of the reference
glaciers measured that year within each region, then take the arithmetic mean of the regional averages, so that
regions with many glaciers (the Alps, Scandinavia) do not dominate. The cumulative series starts at 0 in 1956, like
the earlier US EPA series this dataset used to carry.

    python3 scripts/build.py
"""
import collections, csv, html, pathlib, re, unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
START = 1956


def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().upper()
    return re.sub(r"[^A-Z0-9]", "", s)


def short_norm(s):
    return norm(s.replace("OE", "O").replace("AE", "A").replace("UE", "U"))


def reference_list():
    t = (ROOT / "archive" / "wgms-reference-glaciers.html").read_text(encoding="utf-8", errors="replace")
    # The page has three tables: current reference glaciers, former reference glaciers and 'benchmark' glaciers.
    # Only the first is the reference list.
    table = re.findall(r"<table.*?</table>", t, re.S)[0]
    out = []
    for r in re.findall(r"<tr[^>]*>(.*?)</tr>", table, re.S)[1:]:
        c = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", x))).strip() for x in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, re.S)]
        if len(c) == 3 and c[0].upper() != "REGION":
            out.append(c)
    return out


def main():
    ref = reference_list()
    glaciers = list(csv.DictReader(open(ROOT / "archive" / "fog-glacier.csv", encoding="utf-8")))
    mb = [x for x in csv.DictReader(open(ROOT / "archive" / "fog-mass-balance.csv", encoding="utf-8")) if x["annual_balance"].strip()]
    has = {x["glacier_id"] for x in mb}
    matched = {}
    for reg, cty, name in ref:
        n = norm(name)  # names such as "COLUMBIA (2057)" match FoG short names exactly, digits included
        cands = [g for g in glaciers if g["country"] == cty and g["id"] in has]
        hits = [g["id"] for g in cands if n in (norm(g["short_name"]), short_norm(g["short_name"])) or n in [norm(p) for p in g["names"].split("|")]]
        if not hits:
            hits = [g["id"] for g in cands if n in norm(g["names"])]
        if len(hits) != 1:
            raise SystemExit(f"cannot match reference glacier {reg} / {cty} / {name}: {hits}")
        matched[hits[0]] = (reg, cty, name)
    balances = []
    for x in mb:
        if x["glacier_id"] in matched:
            reg, cty, name = matched[x["glacier_id"]]
            balances.append({"glacier_id": int(x["glacier_id"]), "glacier": re.sub(r"\s*\(\d+\)", "", name).title(), "country": cty, "region": reg.title().replace(" & ", " and "),
                             "year": int(x["year"]), "annual_balance_m_we": float(x["annual_balance"])})
    balances.sort(key=lambda b: (b["region"], b["glacier"], b["year"]))
    years = collections.defaultdict(lambda: collections.defaultdict(list))
    for b in balances:
        years[b["year"]][b["region"]].append(b["annual_balance_m_we"])
    annual, cum = [], 0.0
    for y in sorted(years):
        if y < START:
            continue
        regs = years[y]
        n = sum(len(v) for v in regs.values())
        mean = 0.0 if y == START else sum(sum(v) / len(v) for v in regs.values()) / len(regs)
        cum += mean
        annual.append({"year": y, "mean_annual_balance_m_we": round(mean, 3) if y > START else "",
                       "cumulative_balance_m_we": round(cum, 3), "glaciers": n if y > START else "", "regions": len(regs) if y > START else ""})
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / "glaciers.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Year", "Mean cumulative mass balance", "Number of observations"])
        for a in annual:
            w.writerow([a["year"], a["cumulative_balance_m_we"], a["glaciers"]])
    for name, rows in (("reference-glaciers-annual.csv", annual), ("reference-glacier-balances.csv", balances)):
        with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    print(len(matched), "reference glaciers;", len(balances), "glacier-years;", annual[-1])


if __name__ == "__main__":
    main()
