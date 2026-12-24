"""Check ncaa_demographics.csv against the NCAA spreadsheet it comes from: python3 ncaa_file.py SPREADSHEET. Needs openpyxl.

README.md has the address of the spreadsheet."""
import csv
import sys
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
SHEETS = {"ALL": "2. All Divisions", "D1": "3. Division I", "D2": "4. Division II", "D3": "5. Division III"}


def read(path, corrected=True):
    """{(division, sport, year): [international, all, two or more races]} for athletes: men on men's teams and women on women's teams. With corrected=False, everyone on the sheets as they stand."""
    book = openpyxl.load_workbook(path, data_only=True)
    sheets = {d: [list(r[:33]) for r in book[name].iter_rows(values_only=True)] for d, name in SHEETS.items()}
    one, everyone = sheets["D1"], sheets["ALL"]
    if corrected:
        while one[-1] == everyone[len(one) - 1]:    # the Division I sheet ends with rows left over from the All Divisions sheet
            one.pop()
        assert len(everyone) - len(one) == 72 and one[-3][:2] == ["Women's Water Polo", "Student-Athlete"]
        one[-3][:2] = [None, None]                  # an old label on a row about stunt coaches
        wrestling = max(i for i, r in enumerate(one) if r[0] == "Women's Wrestling")
        stunt = next(r for r in one[wrestling + 1:] if r[1] == "Student-Athlete")
        assert stunt[0] is None                     # the stunt block has no sport name
        stunt[0] = "Women's Stunt"
    out = {}
    for division, rows in sheets.items():
        years = [y or rows[2][i - 1] for i, y in enumerate(rows[2])]       # each year heads two columns, men and women
        sport = position = None
        for r in rows[4:]:
            sport, position = r[0] or sport, r[1] or position
            if position != "Student-Athlete" or r[2] is None:
                continue
            for year, sex, number in zip(years[3:], rows[3][3:], r[3:]):
                if number and (not corrected or sport.startswith("Men's" if sex == "M" else "Women's")):
                    cell = out.setdefault((division, sport.replace(" and Diving", ""), int(year)), [0, 0, 0])
                    cell[0] += number * (r[2] == "International")
                    cell[1] += number
                    cell[2] += number * (r[2] == "Two or More Races")
    return out


if __name__ == "__main__":
    path = sys.argv[1]
    n, as_it_stands = read(path), read(path, corrected=False)
    share = lambda cells, d, y, i: 100 * sum(v[i] for k, v in cells.items() if k[0] == d and k[2] == y) / sum(v[1] for k, v in cells.items() if k[0] == d and k[2] == y)
    for (division, sport, year), total in n.items():
        if division == "ALL":
            assert total == [sum(n.get((d, sport, year), [0, 0, 0])[i] for d in ("D1", "D2", "D3")) for i in range(3)], (sport, year)
    rows = list(csv.DictReader(open(HERE / "ncaa_demographics.csv")))
    ours = {(r["division"], r["sport_display"], int(r["year"])): [int(r["n_international"]), int(r["n_total"])] for r in rows}
    assert len(rows) == len(ours) and ours == {k: v[:2] for k, v in n.items() if k[0] != "ALL" and k[2] >= 2022}
    print(f"ncaa_demographics.csv: all {len(ours)} rows match the NCAA spreadsheet, and its three divisions add up for every sport and year")
    for d in ("D1", "D2", "D3"):
        print(d, "2021-22 to 2025-26:", ", ".join(f"{name} {share(n, d, 2022, i):.2f}% to {share(n, d, 2026, i):.2f}%" for name, i in (("international", 0), ("two or more races", 2))),
              f"(the sheet as it stands: international {share(as_it_stands, d, 2022, 0):.2f}% to {share(as_it_stands, d, 2026, 0):.2f}%)")
