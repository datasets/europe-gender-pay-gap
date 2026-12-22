"""Build the gender pay gap in European countries from three Eurostat tables, through Eurostat's statistics API:
sdg_05_20 (whole economy, by year), earn_gr_gpgr2 (by industry) and earn_gr_gpgr2ag (by age).

Writes data/gender-pay-gap.csv, data/gender-pay-gap-by-industry.csv and data/gender-pay-gap-by-age.csv.
Values are Eurostat's own, to one decimal place (the API gave one industry value unrounded in December 2026). Standard library only. Run: python3 scripts/build.py
"""
import csv
import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/{}?format=JSON&lang=EN"
WHOLE = "B-S_X_O"  # industry, construction and services except public administration and defence
ISO3 = {"BE": "BEL", "BG": "BGR", "CZ": "CZE", "DK": "DNK", "DE": "DEU", "EE": "EST", "IE": "IRL", "EL": "GRC",
        "ES": "ESP", "FR": "FRA", "HR": "HRV", "IT": "ITA", "CY": "CYP", "LV": "LVA", "LT": "LTU", "LU": "LUX",
        "HU": "HUN", "MT": "MLT", "NL": "NLD", "AT": "AUT", "PL": "POL", "PT": "PRT", "RO": "ROU", "SI": "SVN",
        "SK": "SVK", "FI": "FIN", "SE": "SWE", "IS": "ISL", "NO": "NOR", "CH": "CHE", "UK": "GBR", "ME": "MNE",
        "MK": "MKD", "AL": "ALB", "RS": "SRB", "TR": "TUR", "BA": "BIH", "XK": "", "UA": "UKR", "MD": "MDA",
        "GE": "GEO", "LI": "LIE"}
FLAGS = {"b": "break in series", "d": "definition differs", "e": "estimated", "p": "provisional",
         "u": "low reliability", "C": "confidential"}
AGES = {"Y_LT25": "Under 25", "Y25-34": "25 to 34", "Y35-44": "35 to 44", "Y45-54": "45 to 54", "Y55-64": "55 to 64",
        "Y_GE65": "65 and over"}


def fetch(table, split):
    """Return {(split code, area code, year): (value, flags)} and the labels of the split and area codes."""
    req = urllib.request.Request(API.format(table), headers={"User-Agent": "DataHub (+https://datahub.io)"})
    d = json.load(urllib.request.urlopen(req, timeout=120))
    assert d["id"] == ["freq", "unit", split, "geo", "time"], (table, d["id"])
    cat = {i: d["dimension"][i]["category"] for i in d["id"]}
    assert list(cat["freq"]["index"]) == ["A"] and list(cat["unit"]["index"]) == ["PC"], table
    code = [{pos: c for c, pos in cat[i]["index"].items()} for i in (split, "geo", "time")]
    n_geo, n_time = d["size"][3], d["size"][4]
    status, out = d.get("status", {}), {}
    for k in sorted(set(d["value"]) | set(status), key=int):
        rest, t = divmod(int(k), n_time)
        s, g = divmod(rest, n_geo)
        v, flags = d["value"].get(k), status.get(k, "").replace("|", "")
        assert all(f in FLAGS for f in flags), (table, k, flags)
        assert v is not None or set(flags) & {"C", "u"}, (table, k, flags)  # withheld by Eurostat; kept as a blank
        assert v is None or -100 < v < 100, (table, k, v)
        out[code[0][s], code[1][g], code[2][t]] = (v, flags)
    clean = lambda s: re.sub(r"\s+", " ", s.replace("\u2013", "-")).strip()
    return out, {c: clean(x) for c, x in cat[split]["label"].items()}, {c: clean(x) for c, x in cat["geo"]["label"].items()}


def area(code, names):
    group = code.startswith(("EU", "EA"))
    assert group or code in ISO3, f"new area code {code}"
    return {"area": names[code], "area_code": code, "iso3": "" if group else ISO3[code],
            "area_type": "group" if group else "country"}


def cell(v, flags):
    return {"gap_pct": "" if v is None else f"{v:.1f}", "flags": flags,
            "flag_meaning": "; ".join(FLAGS[f] for f in flags)}


def write(name, rows, key, min_rows):
    keys = [tuple(r[k] for k in key) for r in rows]
    assert len(keys) == len(set(keys)) and len(rows) >= min_rows, (name, len(rows))
    with open(ROOT / "data" / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows, {min(r['year'] for r in rows)}-{max(r['year'] for r in rows)}")


def main():
    main_t, _, names = fetch("sdg_05_20", "nace_r2")
    ind, ind_names, geo2 = fetch("earn_gr_gpgr2", "nace_r2")
    age, _, geo3 = fetch("earn_gr_gpgr2ag", "age")
    names = {**geo2, **geo3, **names}
    assert {k[0] for k in main_t} == {WHOLE} and min(k[2] for k in main_t) == "2002"
    assert {k[0] for k in age} == set(AGES), {k[0] for k in age}
    order = lambda k: (k[1].startswith(("EU", "EA")), names[k[1]], k[1], k[2])

    # 2002 and 2006 come from surveys on the older industry classification (Eurostat table earn_gr_gpg)
    rows = [{**area(g, names), "year": y, **cell(*main_t[s, g, y]),
             "industry_classification": "NACE Rev. 1.1" if y < "2007" else "NACE Rev. 2"}
            for s, g, y in sorted(main_t, key=order)]
    write("gender-pay-gap", rows, ["area_code", "year"], 600)

    # From 2007 the whole-economy line in the industry table must be the same series
    clash = [k for k, v in main_t.items() if k[2] >= "2007" and ind.get(k) != v]
    assert not clash, clash[:5]
    pos = {c: i for i, c in enumerate(ind_names)}
    rows = [{**area(g, names), "industry_code": s, "industry": ind_names[s],
             "industry_level": "section" if len(s) == 1 else "total", "year": y, **cell(*ind[s, g, y])}
            for s, g, y in sorted(ind, key=lambda k: (*order(k)[:3], pos[k[0]], k[2]))]
    write("gender-pay-gap-by-industry", rows, ["area_code", "industry_code", "year"], 9500)

    rank = {c: i for i, c in enumerate(AGES)}
    rows = [{**area(g, names), "age_group": AGES[s], "year": y, **cell(*age[s, g, y])}
            for s, g, y in sorted(age, key=lambda k: (*order(k)[:3], rank[k[0]], k[2]))]
    write("gender-pay-gap-by-age", rows, ["area_code", "age_group", "year"], 2500)


if __name__ == "__main__":
    main()
