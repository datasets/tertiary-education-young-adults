"""Build the share of 25 to 34 year olds with tertiary education (a university degree or equivalent, ISCED 2011
levels 5 to 8) in European countries from Eurostat dataset edat_lfse_03 (EU Labour Force Survey), via the
dissemination API:
https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/edat_lfse_03/A..Y25-34.PC.ED5-8.?format=SDMX-CSV
Writes data/tertiary-attainment.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/edat_lfse_03/A..Y25-34.PC.ED5-8.?format=SDMX-CSV"
GEO = {
    "EU27_2020": "European Union (27)", "EA21": "Euro area (21)", "AT": "Austria", "BA": "Bosnia and Herzegovina",
    "BE": "Belgium", "BG": "Bulgaria", "CH": "Switzerland", "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany",
    "DK": "Denmark", "EE": "Estonia", "EL": "Greece", "ES": "Spain", "FI": "Finland", "FR": "France", "HR": "Croatia",
    "HU": "Hungary", "IE": "Ireland", "IS": "Iceland", "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg",
    "LV": "Latvia", "ME": "Montenegro", "MK": "North Macedonia", "MT": "Malta", "NL": "Netherlands", "NO": "Norway",
    "PL": "Poland", "PT": "Portugal", "RO": "Romania", "RS": "Serbia", "SE": "Sweden", "SI": "Slovenia",
    "SK": "Slovakia", "TR": "Türkiye", "UK": "United Kingdom",
}
SEX = {"T": "total", "F": "women", "M": "men"}
FLAGS = {"b": "break in series", "d": "definition differs", "u": "low reliability"}  # Eurostat flag letters


def main():
    text = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=120).read().decode("utf-8-sig")
    vals = {}
    for r in csv.DictReader(io.StringIO(text)):
        assert r["age"] == "Y25-34" and r["unit"] == "PC" and r["isced11"] == "ED5-8", r
        if r["OBS_VALUE"] == "":
            continue
        assert r["geo"] in GEO, f"new geography {r['geo']}: add it to GEO"
        assert set(r["OBS_FLAG"]) <= set(FLAGS), f"new flag {r['OBS_FLAG']}: add it to FLAGS"
        vals[(r["geo"], int(r["TIME_PERIOD"]))] = vals.get((r["geo"], int(r["TIME_PERIOD"])), {}) | {
            r["sex"]: f"{float(r['OBS_VALUE']):g}", r["sex"] + "_flag": r["OBS_FLAG"]}
    order = list(GEO)
    rows = []
    for (geo, year), v in sorted(vals.items(), key=lambda kv: (order.index(kv[0][0]), kv[0][1])):
        letters = set("".join(v.get(s + "_flag", "") for s in SEX))
        rows.append([geo, GEO[geo], year, v.get("T", ""), v.get("F", ""), v.get("M", ""), "; ".join(FLAGS[c] for c in "bdu" if c in letters)])
    assert len(rows) > 900 and any(r[0] == "EU27_2020" and r[2] >= 2024 for r in rows), len(rows)
    with open(ROOT / "data" / "tertiary-attainment.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["geo_code", "country", "year", "total_pct", "women_pct", "men_pct", "notes"])
        w.writerows(rows)
    print(f"{len(rows)} rows, {min(r[2] for r in rows)}-{max(r[2] for r in rows)}")


if __name__ == "__main__":
    main()
