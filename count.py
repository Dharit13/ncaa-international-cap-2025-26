"""Count 2025-26 NCAA teams that list more foreign hometowns than a 20% cap would allow.

python3 count.py ROSTERS.csv [--demographics NCAA.csv]
RULES.md has the rules and AMENDMENTS.md the later changes. Tables go to tables/. No table has a row about a person.
ROSTERS.csv is version 2.1.3 of the roster file.
"""
import argparse
from math import comb
from pathlib import Path

import pandas as pd

import places

HERE = Path(__file__).resolve().parent
TEAM = ["school", "sport", "gender"]
CELL = ["division", "sport", "gender"]
EXCLUDED = ["Simon Fraser", "Hillsdale", "Grove City", "Air Force", "Army West Point", "Navy", "Coast Guard"]   # reasons in RULES.md and AMENDMENTS.md
PROVISIONAL = ["Roosevelt", "University of California, Merced", "Jamestown", "Menlo", "Point Park", "Middle Georgia State", "Carlow", "Penn State Brandywine", "Regent"]      # not in the NCAA's count of teams; source in section 20 of AMENDMENTS.md
POWER = ["Atlantic Coast Conference", "Big Ten Conference", "Big 12 Conference", "Southeastern Conference"]
SHARES = [0, .1, .2, .3, .5]
RUNNING = ["cross_country", "track_indoor", "track_outdoor"]
HEADINGS = {"", "alpinenordic", "c", "capt", "cl", "discipline", "eligibility", "event", "events", "exp", "ht", "id od", "indoor", "letters",
            "rowing roster", "weapon", "wt class"}         # table headings that version 2.1.2 lists as athletes
NOTES = pd.read_csv(HERE / "list_notes.csv").set_index(TEAM)
DOUBT, NOTES = NOTES.note[NOTES.action == "doubt"], NOTES[NOTES.action != "doubt"].copy()      # lists that count as 2025-26 although their season is in doubt
NEWER = "in version 2.1.2 only: may be the 2026-27 list"
YEAR = r"(?<!\d)20\d\d(?!\d)"
BASIS = "listed hometowns; not citizenship; cap not in force"


def limit(n):
    return n // 5 if n >= 10 else 1


def expected(intl, cap, exempt):
    """Chance that a team is over, and its expected places over, if each athlete is exempt with this chance."""
    if intl <= cap:
        return 0.0, 0.0
    p = [comb(intl, k) * (1 - exempt) ** k * exempt ** (intl - k) for k in range(cap + 1, intl + 1)]
    return sum(p), sum(q * j for j, q in enumerate(p, 1))


def check():
    for n, want in {1: 1, 4: 1, 9: 1, 10: 2, 14: 2, 15: 3, 19: 3, 20: 4, 28: 5, 40: 8, 105: 21}.items():
        assert limit(n) == want, f"a team of {n} should be allowed {want}, not {limit(n)}"
    assert expected(3, 2, 0) == (1, 1) and expected(2, 2, 0) == (0, 0) and expected(5, 2, 0) == (1, 3)
    assert abs(expected(3, 2, .5)[0] - .125) < 1e-12 and abs(expected(4, 2, .5)[1] - (4 / 16 + 2 / 16)) < 1e-12
    d = pd.DataFrame([("A", "golf", "Men", "D1", "c", "foreign")] * 2 + [("A", "golf", "Men", "D1", "c", "us")] * 7
                     + [("B", "golf", "Men", "D1", "c", "foreign")] * 2 + [("B", "golf", "Men", "D1", "c", "us")] * 8,
                     columns=TEAM + ["division", "conference", "place"])
    assert teams(d).set_index("school").over.to_dict() == {"A": True, "B": False}


def teams(rows, corrected=None):
    t = rows.groupby(TEAM, sort=True).agg(division=("division", "first"), conference=("conference", "first"),
                                          listed=("place", "size"),
                                          foreign=("place", lambda s: int((s == "foreign").sum())),
                                          unknown=("place", lambda s: int((s == "unclear").sum()))).reset_index()
    if corrected is not None:
        t = t.set_index(TEAM)
        corrected = corrected[corrected.index.isin(t.index)]      # a school can ask for a whole list to come out of the file
        t.loc[corrected.index, ["listed", "foreign", "unknown"]] = corrected[["listed", "foreign", "unknown"]]
        t = t.reset_index()
    t["limit"] = t.listed.map(limit)
    t["places_over"] = (t.foreign - t.limit).clip(lower=0)
    t["over"] = t.places_over > 0
    t["over_if_unknown_counted"] = t.foreign + t.unknown > t.limit
    median = t.groupby(CELL).listed.transform("median")
    t["many_unknown"] = t.unknown >= .2 * t.listed
    t["short_list"] = (t.listed < median / 2) | ((t.sport == "basketball") & (t.listed < 10))   # under 10 the limit changes too
    t["note"] = [NOTES.note.get(k, "") for k in zip(*(t[c] for c in TEAM))]
    t["weak"] = t.many_unknown | t.short_list | (t.note != "")
    return t


def load(path):
    return pd.read_csv(path, dtype=str, keep_default_na=False, usecols=TEAM + ["athletic_year", "division", "conference", "hometown_raw", "origin", "high_school", "first_name", "last_name", "source_url", "class_standing"])


def is_new(rows):
    """True for a file after v2.1.2. It has the corrected lists, labels seasons that are not confirmed and no longer has the lists that list_notes.csv drops."""
    return rows.athletic_year.eq("unknown").any() or not rows.set_index(TEAM).index.isin(NOTES.index[NOTES.action == "drop"]).any()


def pages(rows):
    """One roster page per team. Links that return data and no page become the site's front page."""
    return rows.drop_duplicates(TEAM).set_index(TEAM).source_url.str.replace(r"^https?://([^/:]+)(:[0-9]+)?/[^/]*api/.*", r"https://\1", regex=True)


def prepare(rows):
    """Fix known errors in a roster file, read each hometown and keep one row per athlete on a team. AMENDMENTS.md lists the errors."""
    wrong = (rows.school.isin(["Pacific", "Saint Francis"]) | (rows.school == "Augustana SD") & (rows.sport == "ice_hockey")) & (not is_new(rows))    # in version 2.1.2
    rows.loc[wrong, "division"] = "D1"
    rows["school"] = rows.school.replace("University of New England", "New England")
    shifted = (rows.school == "Clemson") & (rows.hometown_raw == "") & (not is_new(rows))      # in version 2.1.2 Clemson's hometowns are in the high_school column
    rows.loc[shifted, "hometown_raw"] = rows.high_school[shifted]
    rows["place"] = [places.read(h, o == "domestic") for o, h in zip(rows.origin, rows.hometown_raw)]
    rows["name"] = [places.clean(f"{a} {b}") for a, b in zip(rows.first_name, rows.last_name)]
    old = (rows.school == "Hofstra") & rows.source_url.str.endswith("tennis/roster/season/2026")     # men's tennis: in version 2.1.2 this address shows a 2011-12 list
    rows = rows[~rows.name.isin(HEADINGS) & ~old]
    rows = rows.iloc[(rows.place == "unclear").argsort(kind="stable")]    # of two copies, keep the one with a readable hometown
    two = (rows.school == "Beloit") & (rows.sport == "ice_hockey")        # two athletes with one name
    rows = rows[two | ~rows.duplicated(TEAM + ["name"])]
    team = list(zip(rows.school, rows.sport, rows.gender, rows.hometown_raw))      # an athlete listed again by last name only
    ends = {(t, n.split(" ", i)[-1]) for t, n in zip(team, rows.name) for i in range(1, n.count(" ") + 1)}
    rows = rows[[x not in ends for x in zip(team, rows.name)]]
    wc = rows.school == "Western Caro."                                   # in version 2.1.2 its men's lists repeat every name on the women's lists
    women = set(zip(rows.sport[wc & (rows.gender == "Women")], rows.name[wc & (rows.gender == "Women")]))
    repeated = pd.Series([x in women for x in zip(rows.sport, rows.name)], index=rows.index)
    rows = rows[~(wc & (rows.gender == "Men") & repeated)]
    return rows[~rows.set_index(TEAM).index.isin(NOTES.index[NOTES.action == "drop"])].sort_index()


def a_class_up(rows, dated):
    """Teams whose athletes are mostly a class higher here than on another school's list with a confirmed season, so probably the next season's list."""
    x = rows.assign(level=rows.class_standing.map({"Fr": 1, "So": 2, "Jr": 3, "Sr": 4, "Gr": 5}), home=rows.hometown_raw.map(places.clean),
                    hs=rows.high_school.map(places.clean), dated=rows.set_index(TEAM).index.map(dated))[TEAM + ["name", "level", "home", "hs", "dated"]]
    x = x.merge(x[x.dated], on=["sport", "gender", "name"], suffixes=("", "_2"))
    x = x[(x.school != x.school_2) & ((x.home == x.home_2) & (x.home != "") | (x.hs == x.hs_2) & (x.hs != ""))]
    step = (x.level - x.level_2).groupby([x[c] for c in TEAM])
    return step.agg(lambda s: (s > 0).sum() > (s <= 0).sum())


def total(t, name, exempt=None, filled=None):
    """One summary line. exempt is a chance, or a Series of chances by team. filled is the chance that an unknown hometown is foreign."""
    if exempt is None and filled is None:
        over, places_over = t.over.astype(float), t.places_over.astype(float)
    else:
        if filled is not None:
            pairs = [expected(u, c - f, 1 - p) if f <= c else (1.0, f - c + u * p) for f, u, c, p in zip(t.foreign, t.unknown, t.limit, filled)]
        else:
            e = exempt if isinstance(exempt, pd.Series) else pd.Series(exempt, index=t.index)
            pairs = [expected(i, c, x) for i, c, x in zip(t.foreign, t.limit, e)]
        over, places_over = (pd.Series(v, index=t.index) for v in zip(*pairs))
    out = {"scenario": name, "teams": len(t), "teams_over": over.sum(), "pct_teams": 100 * over.mean(),
           "listings": t.listed.sum(), "places_over": places_over.sum(), "pct_listings": 100 * places_over.sum() / t.listed.sum()}
    for d in ("D1", "D2", "D3"):
        m = t.division == d
        out |= {f"{d}_teams": m.sum(), f"{d}_over": over[m].sum(), f"{d}_places_over": places_over[m].sum(), f"{d}_listings": t.listed[m].sum()}
    return out


def usual_rate(t):
    """Chance that an unknown hometown is foreign: the share among known hometowns for the same division, sport and gender."""
    g = t.groupby(CELL)[["foreign", "listed", "unknown"]].transform("sum")
    return (g.foreign / (g.listed - g.unknown)).fillna(0)


def count_unknown(t):
    t = t.assign(foreign=t.foreign + t.unknown, places_over=(t.foreign + t.unknown - t.limit).clip(lower=0))
    return t.assign(over=t.places_over > 0)


def uneven(t, odds):
    """The matched count, teams and places, if a foreign hometown on a team over the limit had these odds of being international against one on another team in its group."""
    chance = pd.Series(0.0, index=t.index)               # a team at or under the limit cannot be over, whatever its chance is
    for _, g in t.groupby(CELL):
        on, off, want = g.foreign[g.over].sum(), g.foreign[~g.over].sum(), (g.kept * g.foreign).sum()
        low, high = 0.0, 1.0
        for _ in range(60):
            p = (low + high) / 2
            q = odds * p / (1 - p + odds * p)
            low, high = (p, high) if on * q + off * p < want else (low, p)
        chance[g.index[g.over]] = q
    return [sum(x) for x in zip(*(expected(i, c, 1 - p) for i, c, p in zip(t.foreign, t.limit, chance)))]


def by(t, keys):
    g = t.assign(unk=t.over_if_unknown_counted, p50=[expected(i, c, .5)[0] for i, c in zip(t.foreign, t.limit)]).groupby(keys)
    out = g.agg(teams=("over", "size"), teams_over=("over", "sum"), over_if_unknown_counted=("unk", "sum"), over_if_half_exempt=("p50", "sum"),
                listings=("listed", "sum"), foreign=("foreign", "sum"), unknown=("unknown", "sum"), places_over=("places_over", "sum")).reset_index()
    out.insert(len(keys) + 2, "pct_teams", (100 * out.teams_over / out.teams).round(1))
    out["pct_foreign_of_known"] = (100 * out.foreign / (out.listings - out.unknown)).round(1)
    if "matched" in t:
        out.insert(len(keys) + 3, "over_matched_to_ncaa", g.matched.sum().round(1).values)
    return out.round({"over_if_half_exempt": 1})


def main():
    a = argparse.ArgumentParser()
    a.add_argument("rosters")
    a.add_argument("--demographics", default=HERE / "ncaa_demographics.csv")
    a = a.parse_args()
    check()
    out = HERE / "tables"
    save = lambda d, n: d.to_csv(out / n, index=False, lineterminator="\n")

    label = {"domestic": "us", "international": "foreign", "unknown": "unclear"}
    r = load(a.rosters)
    new = is_new(r)
    print("read as", "a file after v2.1.2" if new else "v2.1.2")
    if new:                                              # its own season labels replace these notes
        NOTES.drop(NOTES.index[NOTES.note == NEWER], inplace=True)
    raw = teams(r.assign(place=r.origin.map(label)))
    print("in list_notes.csv but not in the file:", list(NOTES.index.difference(raw.set_index(TEAM).index)))
    r = prepare(r)
    corrected = pd.read_csv(HERE / "corrected_lists.csv", keep_default_na=False).set_index(TEAM)[:0 if new else None]
    every = teams(r, corrected)
    link = r.drop_duplicates(TEAM).set_index(TEAM).source_url
    link.update(corrected.roster_page)
    no_year = ~link.str.replace(r"^https?://[^/]+", "", regex=True).str.contains(YEAR) & (link.index.get_level_values("sport") != "basketball")     # basketball was collected again by season
    if new:
        no_year = r.athletic_year.ne("2025-26").groupby([r[c] for c in TEAM]).any()
    shown = pd.read_csv(HERE / "lists_without_season.csv", keep_default_na=False).set_index(TEAM).shown_by[:None if new else 0]      # from the roster file's folder: why a list whose link names no season counts as 2025-26
    no_year_in_link = (~r.source_url.str.replace(r"^https?://[^/]+", "", regex=True).str.contains(YEAR)).groupby([r[c] for c in TEAM]).any()      # of some athletes or all
    team = every.set_index(TEAM).index
    every["no_season"], every["bare_link"] = team.map(no_year), team.map(no_year_in_link)
    every["shown_by"] = ["" if unknown else shown.get(k, "") if bare else "link" for k, unknown, bare in zip(team, every.no_season, every.bare_link)]
    assert not new or (every.shown_by != "").eq(~every.no_season).all(), "the roster file and lists_without_season.csv do not fit together: check the SHA-256 of the roster file (README.md)"
    every["weak"] |= every.no_season
    left_out = every.school.isin(EXCLUDED)
    t = every[~left_out].reset_index(drop=True)

    lines = [total(t, "Main: known foreign hometowns")]
    lines += [total(count_unknown(t), "Unknown origins counted as international"),
              total(t, "Unknown origins filled at the usual rate for the division, sport and gender", filled=usual_rate(t)),
              total(t[~t.weak], "Weak lists removed"),
              total(t[t.sport != "track_indoor"], "Indoor track left out")]
    run = r[r.sport.isin(RUNNING) & ~r.school.isin(EXCLUDED)].assign(sport="running")
    run = run.iloc[(run.place == "unclear").argsort(kind="stable")]
    run = teams(run[~run.duplicated(TEAM + ["name"])])                   # each runner once
    lines.append(total(pd.concat([t[~t.sport.isin(RUNNING)], run], ignore_index=True), "Cross country, indoor and outdoor track as one team"))
    usual = t[~t.no_season].groupby(CELL)[["over", "places_over"]].mean()
    average = t.assign(**{c: t[c].astype(float).where(~t.no_season, t.set_index(CELL).index.map(usual[c])) for c in usual})
    assert average[["over", "places_over"]].notna().all(axis=None)
    lines.append(total(average, "Lists with no confirmed season given the average result of the others in the division, sport and gender"))
    lines += [total(t, f"{int(100 * s)}% of foreign-hometown athletes exempt", s) for s in SHARES]
    if a.demographics:
        n = pd.read_csv(a.demographics)
        n = n[(n.role == "student_athlete") & (n.division != "ALL")].copy()
        n["gender"] = n.gender.str.capitalize()
        name = n.sport_display.str.replace(r"^(Men|Women)'s ", "", regex=True).str.lower().str.replace("acrobat and ", "acro ").str.replace(" ", "_")
        n["sport_slug"] = n.sport_slug.fillna(name)
        n = n.groupby(["year", "division", "sport_slug", "gender"])[["n_international", "n_total"]].sum()
        cell = t.groupby(CELL)[["foreign", "listed"]].sum()
        ours = cell.foreign / cell.listed
        latest = (n.n_international / n.n_total)[2026].reindex(ours.index)
        assert latest.notna().all()
        for year, season in ((2026, "2025-26"), (2025, "2024-25"), (2023, "2022-23")):
            rate = (n.n_international / n.n_total)[year].reindex(ours.index).fillna(latest)
            share = (1 - rate / ours).clip(0, 1).where(ours > 0, 0)   # no foreign hometowns, nothing to exempt
            e = pd.Series(t.set_index(CELL).index.map(share), index=t.index, dtype=float)
            lines.append(total(t, f"Exploratory: exempt share matched to NCAA demographics, {season}", e))
            if year == 2026:
                t["matched"], t["kept"] = [expected(i, c, x)[0] for i, c, x in zip(t.foreign, t.limit, e)], 1 - e
                save(pd.DataFrame({"ours_pct": 100 * ours, "ncaa_pct": 100 * rate, "implied_exempt": share, "listings": cell.listed}).reset_index().round(3), "ncaa_share_by_cell.csv")
        d = n.groupby(["year", "division"])[["n_international", "n_total"]].sum().loc[2022:].reset_index()
        save(d.assign(pct=(100 * d.n_international / d.n_total).round(2)), "ncaa_share_by_division.csv")
    lines.append(total(raw, "Sensitivity: roster file as it is, its own origin column, no exclusions"))
    lines.append(total(every, "Sensitivity: main count, no school left out"))
    has_over, up = t.groupby("school").over.any(), a_class_up(r, ~no_year)
    facts = {"unknown_hometowns": t.unknown.sum(), "teams_with_no_readable_hometown": (t.unknown == t.listed).sum(), "weak_teams": t.weak.sum(),
             "corrected_lists": corrected.index.isin(raw.set_index(TEAM).index).sum(), "lists_with_no_confirmed_season": t.no_season.sum(),
             "of_these_a_class_above_another_school_s_2025_26_list": up[up].index.isin(t[t.no_season].set_index(TEAM).index.difference(corrected.index)).sum(), "schools": len(has_over), "schools_with_a_team_over": has_over.sum(), "teams_in_file": len(raw),
             "lists_whose_link_names_no_season": t.bare_link.sum(), "of_these_over_on_hometown_count": (t.bare_link & t.over).sum()}
    if a.demographics:
        d1 = t.division == "D1"
        facts |= {"matched_schools_with_a_team_over": (1 - (1 - t.matched).groupby(t.school).prod()).sum(), "matched_pct_of_foreign_hometowns_kept": 100 * (t.kept * t.foreign).sum() / t.foreign.sum(),
                  "matched_teams_over_if_whole_teams_are_exempt": (t.kept * t.over).sum(), "matched_places_over_if_whole_teams_are_exempt": (t.kept * t.places_over).sum(),
                  "matched_d1_pct_places_over_if_whole_teams_are_exempt": 100 * (t.kept * t.places_over)[d1].sum() / t.listed[d1].sum()}
        # from here on: added after the results were known (section 20 of AMENDMENTS.md)
        assert abs(uneven(t, 1)[0] - t.matched.sum()) < .01
        for name, odds in (("twice", 2), ("three_times", 3), ("half", .5)):
            facts[f"matched_teams_over_if_{name}_the_odds"], facts[f"matched_places_over_if_{name}_the_odds"] = uneven(t, odds)
        facts |= {f"matched_pct_of_foreign_hometowns_taken_out_{d}": 100 * (1 - (g.kept * g.foreign).sum() / g.foreign.sum()) for d, g in t.groupby("division")}
        one, at = t.places_over == 1, t.foreign == t.limit
        us_athlete = one & (t.foreign <= (t.listed + 1).map(limit)) | at & (t.foreign > (t.listed - 1).map(limit))
        ncaa = pd.read_csv(HERE / "ncaa_participation.csv").set_index(CELL)      # teams and athletes in the 28 sports, 2025-26
        provisional = every.school.isin(PROVISIONAL)
        assert set(PROVISIONAL) <= set(every.school), "a provisional member is missing or spelled another way"
        short = (ncaa.teams - every[~provisional].groupby(CELL).size().reindex(ncaa.index).fillna(0)).clip(lower=0)
        added = t.groupby(CELL)[["over", "matched"]].mean().mul(short, axis=0).sum()                      # at the rates of their groups
        longer = (ncaa.athletes / ncaa.teams / every[~provisional].groupby(CELL).listed.mean()).clip(lower=1).fillna(1)     # the same schools on both sides; two small groups have no NCAA figure
        full = (t.listed * t.set_index(CELL).index.map(longer)).round().astype(int)
        long = t.listed > 2.5 * every.groupby(CELL).listed.transform("median")[~left_out].reset_index(drop=True)
        facts |= {"over_by_one": one.sum(), "at_the_limit": at.sum(), "of_both_one_us_athlete_more_or_fewer_changes_the_result": us_athlete.sum(),
                  "teams_reported_by_ncaa_2025_26": ncaa.teams.sum(), "athletes_reported_by_ncaa_2025_26": ncaa.athletes.sum(), "teams_at_provisional_members": provisional.sum(), "places_listed_at_active_members": every.listed[~provisional].sum(), "teams_missing_by_group": short.sum(), "missing_teams_would_add": added.over, "missing_teams_would_add_to_the_matched_count": added.matched,
                  "teams_over_if_lists_were_as_long_as_reported": (t.foreign > full.map(limit)).sum(), "lists_over_2_5_times_the_usual_length": long.sum(), "of_these_cross_country": (long & (t.sport == "cross_country")).sum()}
    save(pd.DataFrame(facts.items(), columns=["fact", "value"]), "facts.csv")
    s = pd.DataFrame(lines).round(2)
    save(s, "summary.csv")
    save(by(t, ["division"]), "by_division.csv")
    save(by(t, ["sport", "gender"]), "by_sport.csv")
    save(by(t, CELL), "by_division_sport_gender.csv")
    save(by(every[left_out], ["school"]).assign(basis=BASIS), "excluded_schools.csv")
    save(t.assign(shown_by=t.shown_by.replace("", "not confirmed" if new else "no record")).groupby("shown_by").agg(lists=("over", "size"), over_on_hometown_count=("over", "sum")).sort_values("lists", ascending=False).reset_index(), "season_shown_by.csv")

    home = t[(t.division == "D1") & (t.sport == "basketball") & (t.gender == "Men") & t.conference.isin(POWER)].set_index("school").conference
    assert len(home) == 68, "a conference label is missing or spelled another way"
    big = t[t.school.isin(home.index)].assign(home=lambda x: x.school.map(home))
    everything, big = big, big[big.sport != "track_indoor"]   # Breaking Strides seems to count track once
    save(by(big, ["sport", "gender"]), "power68_by_sport.csv")
    save(by(big, ["home", "school"]).drop(columns=["over_matched_to_ncaa", "over_if_half_exempt"]).assign(basis=BASIS), "power68_by_school.csv")      # the matched count cannot say which teams are over
    rows68 = [total(big, "Indoor track left out"), total(count_unknown(big), "Indoor track left out, unknown origins counted as international"), total(everything, "All teams")]
    save(pd.DataFrame(rows68).round(2)[["scenario", "teams", "teams_over", "pct_teams", "listings", "places_over", "pct_listings"]], "power68.csv")

    pub = pd.read_csv(HERE / "published.csv", dtype=str, keep_default_na=False)
    pick = lambda p: big if not p.sport else every[(every.sport == p.sport) & every.division.isin(p.divisions.split("+")) & (every.gender.eq(p.gender) | (not p.gender))]
    ours = [pick(p) for p in pub.itertuples()]        # most of the other counts seem to leave no school out
    pub["our_over"], pub["our_teams"] = [x.over.sum() for x in ours], [len(x) for x in ours]
    pub["our_pct"] = [round(100 * x.over.mean(), 1) for x in ours]
    pub["our_over_if_unknown_counted"], pub["our_places_over"] = [x.over_if_unknown_counted.sum() for x in ours], [x.places_over.sum() for x in ours]
    save(pub, "comparison.csv")

    page = pages(r)
    page.update(corrected.roster_page)
    if not new:                                           # version 2.1.2 links to another season
        page["Old Dominion", "lacrosse", "Women"] = "https://odusports.com/sports/womens-lacrosse/roster/season/2025-26"
        page["Purdue", "volleyball", "Women"] = "https://purduesports.com/sports/volleyball/roster/season/2025"
    t["roster_page"] = [page[k] for k in zip(*(t[c] for c in TEAM))]
    t["counted_from"] = ["corrected list" if k in corrected.index else "roster file" if new else "public file" for k in zip(*(t[c] for c in TEAM))]
    flags = [("many unknown hometowns", t.many_unknown), ("short list", t.short_list), ("season not confirmed", t.no_season)]
    in_doubt = [DOUBT.get(k, "") if new else "" for k in zip(*(t[c] for c in TEAM))]
    assert not new or sum(x != "" for x in in_doubt) == len(DOUBT) and not t.no_season[[x != "" for x in in_doubt]].any(), "a list in doubt is not in the file, or its season is not confirmed"
    result = ["places_over_on_hometown_count", "over_on_hometown_count"]
    names = {"foreign": "foreign_hometowns", "unknown": "unknown_hometowns", "places_over": result[0], "over": result[1], "shown_by": "season_shown_by"}
    release = t.rename(columns=names).assign(
        basis=BASIS, season_in_doubt=in_doubt, season=["not confirmed" if x else "2025-26" for x in t.no_season | (t.note == NEWER)], flag=["; ".join([x for x, on in flags if on[i]] + [t.note[i]] * (t.note[i] != "")) for i in t.index])
    release[result] = release[result].astype(object).where(t.unknown < t.listed, "")   # no hometown to go by
    save(release[TEAM + ["season", "season_shown_by", "season_in_doubt", "division", "conference", "listed", "foreign_hometowns", "unknown_hometowns", "limit", *result, "basis", "flag", "counted_from", "roster_page"]], "team_table.csv")

    end = r[r.origin != "domestic"].assign(ending=lambda x: x.hometown_raw.str.rsplit(",", n=1).str[-1].str.strip())
    end = end.drop_duplicates(["school", "gender", "name", "ending", "place"])      # a runner on three lists is one athlete
    end = end.groupby(["ending", "place"]).size().reset_index(name="athletes").rename(columns={"place": "read_as"})
    save(end[(end.athletes >= 3) & (end.ending != "")].sort_values("athletes", ascending=False, kind="stable"), "hand_check_places.csv")
    print(s[["scenario", "teams", "teams_over", "pct_teams", "places_over", "pct_listings", "D1_over", "D2_over", "D3_over"]].to_string())


if __name__ == "__main__":
    main()
