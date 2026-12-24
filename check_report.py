"""Fail if a statement in report.md no longer matches the tables. The rest of the text is guarded by a hash only.

README.md lists the figures in the report that this script does not test."""
import hashlib
import re
from pathlib import Path

import pandas as pd

HERE, TEAM = Path(__file__).resolve().parent, ["school", "sport", "gender"]
read = lambda n, folder="tables": pd.read_csv(HERE / folder / f"{n}.csv", keep_default_na=False)
old = lambda n: read(n, "version-2.1.2")      # the count before the recount
keys = lambda x: pd.MultiIndex.from_frame(x[TEAM])
s, d, g, c = read("summary").set_index("scenario"), read("by_division").set_index("division"), read("by_sport"), read("comparison").set_index("key")
t, p, p_old, cells = read("team_table"), read("power68").set_index("scenario"), old("power68").set_index("scenario"), read("by_division_sport_gender").set_index(["division", "sport", "gender"])
s_old, moved, shown = old("summary").set_index("scenario"), read("recount_changes"), read("season_shown_by").set_index("shown_by").lists
f, left, notes = read("facts").set_index("fact").value, read("excluded_schools").set_index("school"), pd.read_csv(HERE / "list_notes.csv")
ncaa = pd.read_csv(HERE / "ncaa_demographics.csv")
form = read("ncaa_share_by_division").set_index(["year", "division"])
form = 100 * form.n_international / form.n_total
row = lambda start, s=s: s[s.index.str.startswith(start)].iloc[0]
main, main_old = row("Main"), row("Main", s_old)
match, match25, match23 = (row(f"Exploratory: exempt share matched to NCAA demographics, {x}") for x in ("2025-26", "2024-25", "2022-23"))
match_old = row("Exploratory: exempt share matched to NCAA demographics, 2025-26", s_old)
AGAIN = ": check the SHA-256 of the roster file (README.md) and run count.py again"
RERUN = "the tables no longer agree with each other or with the report" + AGAIN
n = lambda x: f"{x:,.0f}"
near = lambda x, step: n(step * round(x / step))
d1 = lambda x: f"{100 * x.D1_places_over / x.D1_listings:.1f}%"
pct = lambda x: f"{n(x.teams_over)} ({x.pct_teams:.0f}%)"
part = lambda x: f"{n(x.teams_over)} of {n(x.teams)} ({x.pct_teams:.0f}%)"
over = t.over_on_hometown_count.astype(str) == "True"
season_open, doubt = t.season != "2025-26", t.season_in_doubt != ""
early, later, played = (t.season_in_doubt == x for x in ("web archive copy of July or August 2025", "does not fit the school's 2026-27 page", "does not fit the school's 2025-26 statistics"))
assert (early | later | played).equals(doubt), RERUN
word = "none one two three four five six seven eight nine ten".split()
top = over.groupby(t.sport).sum().sort_values(ascending=False)
sport = lambda name, gender: g[(g.sport == name) & (g.gender == gender)].iloc[0]
tennis = over[(t.division == "D2") & (t.sport == "tennis") & (t.gender == "Men")]
large = g[g.teams >= 100]
assert list(top.index[:4]) == ["tennis", "golf", "soccer", "basketball"] and sport("wrestling", "Men").teams_over + sport("wrestling", "Women").teams_over == 0, RERUN
assert (large.teams_over / large.teams < .1).sum() == 10 and .58 < f.matched_schools_with_a_team_over / f.schools < .62 and 48 < f.matched_pct_of_foreign_hometowns_kept < 52, RERUN
assert f.teams_in_file - left.teams.sum() - main.teams == 0 and not keys(notes[notes.action == "drop"]).isin(keys(t)).any(), RERUN
pages = pd.read_csv(HERE / "page_check.csv").drop(columns="division").merge(t, on=TEAM)      # these teams must keep the counts found on their roster pages
assert all((pages[f"{a}_on_page"] == pages[b]).all() and (pages[f"{x}_in_study"] == pages[b]).all() for a, b, x in (("listed", "listed", "listed"), ("foreign", "foreign_hometowns", "foreign"), ("blank", "unknown_hometowns", "unknown"))), "a team in page_check.csv has other counts now" + AGAIN
assert (pages.groupby("division").size() == 10).all() and (pages.flag == "").all() and (pages.foreign_hometowns - pages.limit).between(0, 1).all(), RERUN

teams_short = f.teams_reported_by_ncaa_2025_26 - f.teams_in_file + f.teams_at_provisional_members
assert near(teams_short, 50) == near(f.teams_missing_by_group, 50), RERUN
assert (t.assign(teams=1, over=over, places=pd.to_numeric(t.places_over_on_hometown_count)).groupby("division")[["teams", "listed", "foreign_hometowns", "unknown_hometowns", "over", "places"]].sum().to_numpy()
        == d[["teams", "listings", "foreign", "unknown", "teams_over", "places_over"]].to_numpy()).all(), "team_table.csv does not add up to by_division.csv" + AGAIN
assert (t.limit == (t.listed // 5).where(t.listed >= 10, 1)).all(), "a limit in team_table.csv is wrong" + AGAIN
assert hashlib.sha256((HERE / "count.py").read_bytes()).hexdigest() in (HERE / "AMENDMENTS.md").read_text(), "count.py is not the version whose SHA-256 is in AMENDMENTS.md: take it from the repository again"
claims = [f"rosters for {n(main.teams)} NCAA teams in all three divisions. For {season_open.sum()} of the rosters the season is not confirmed, and for at least {doubt.sum()} more it is in doubt.", f"One puts about {near(main.teams_over, 50)} of those teams over the cap and the other about {near(match.teams_over, 50)}, or {main.pct_teams:.0f}% and {match.pct_teams:.0f}%.",
          f"{n(main.teams_over)} teams would have been over, by {n(main.places_over)} roster places. That is {main.pct_listings:.0f}% of the {n(main.listings)} places",
          "(" + ", ".join(f"{f[f'matched_pct_of_foreign_hometowns_taken_out_{x}']:.0f}% in {name}" for x, name in (("D1", "Division I"), ("D2", "Division II"), ("D3", "Division III"))) + ")",
          f"On average {n(match.teams_over)} teams would have been over, by {n(match.places_over)} places ({match.pct_listings:.1f}%)",
          f"twice the odds of one on any other team, the matched count would be about {near(f.matched_teams_over_if_twice_the_odds, 10)} teams, with three times the odds {near(f.matched_teams_over_if_three_times_the_odds, 10)}, and with half the odds {near(f.matched_teams_over_if_half_the_odds, 10)}.",
          f"My roster file has {n(f.teams_in_file)} teams in {t.sport.nunique()} sports, {n(left.teams.sum())} at the seven schools I left out (see The bill) and {n(f.teams_at_provisional_members)} at nine provisional members.",
          f"adds up to {n(f.teams_reported_by_ncaa_2025_26)} men's and women's teams in the same sports for 2025-26, so about {near(teams_short, 50)} are missing. At the rates of their divisions and sports they would add about {near(f.missing_teams_would_add, 10)} teams to the hometown count and {near(f.missing_teams_would_add_to_the_matched_count, 10)} to the matched count.",
          f"My file has {100 * (1 - f.places_listed_at_active_members / f.athletes_reported_by_ncaa_2025_26):.0f}% fewer athletes than schools reported to the NCAA.", f"with only US athletes added, about {near(main.teams_over - f.teams_over_if_lists_were_as_long_as_reported, 10)} fewer teams would be over",
          f"{n(f.unknown_hometowns)} hometowns ({100 * f.unknown_hometowns / main.listings:.0f}%) are unknown (blank or unclear). They count as not foreign, also on {n(f.teams_with_no_readable_hometown)} teams with none known.",
          f"On the hometown count {n(f.over_by_one)} teams would have been over by one athlete and {n(f.at_the_limit)} more were exactly at their limit.", f"and for about {near(f.of_both_one_us_athlete_more_or_fewer_changes_the_result, 50)} so can one US athlete",
          f"{n(f.weak_teams)} lists are weak. For {season_open.sum()} of these the season is not confirmed", f"The other {n(f.weak_teams - season_open.sum())} have 20% or more", f"or show one skiing discipline ({word[t.flag.str.contains('one skiing discipline').sum()]})",
          f"{n(f.lists_whose_link_names_no_season)} lists have links that name no season, and {n(f.of_these_over_on_hometown_count)} of them are for teams over on the hometown count.", f"For {n(shown['project records'] + shown['April file'])} it is my project records, later checks or a file saved in April 2026",
          f"Besides the {season_open.sum()} and the {n(shown['project records'] + shown['April file'])}, the season of at least {doubt.sum()} lists is in doubt, and {word[(doubt & over).sum()]} of these teams are over on the hometown count. {word[early.sum()].capitalize()} of the {doubt.sum()} are web archive copies from July and August 2025", f"The other {word[(later | played).sum()]} are among 88 lists that did not fit"]
assert not t.season_shown_by[doubt].isin(["project records", "April file", ""]).any(), RERUN
assert f.weak_teams == (t.flag != "").sum() and shown["not confirmed"] == season_open.sum() and (t.season_shown_by[season_open] == "").all() and (t.season_shown_by[~season_open] != "").all() and shown.sum() == len(t), RERUN

for x, name in (("D1", "Division I"), ("D2", "Division II"), ("D3", "Division III")):
    r = d.loc[x]
    claims.append(f"| {name} | {n(r.teams)} | {n(r.teams_over)} ({100 * r.teams_over / r.teams:.0f}%) | {n(r.places_over)} | {n(r.over_matched_to_ncaa)} ({100 * r.over_matched_to_ncaa / r.teams:.0f}%) | {n(match[f'{x}_places_over'])} |")
claims.append(f"| All | {n(main.teams)} | {pct(main)} | {n(main.places_over)} | {pct(match)} | {n(match.places_over)} | | All, on version 2.1.2 with {n(old('facts').set_index('fact').value.corrected_lists)} corrected lists | {n(main_old.teams)} | {pct(main_old)} | {n(main_old.places_over)} | {pct(match_old)} | {n(match_old.places_over)} |")
yes = lambda x: moved[x].astype(str) == "True"
up, down, again = ~yes("over_on_hometown_count_before") & yes("over_on_hometown_count_now"), yes("over_on_hometown_count_before") & ~yes("over_on_hometown_count_now"), moved.why == "read again"
assert up.sum() - down.sum() == main.teams_over - main_old.teams_over and (moved.why == "athletes listed twice").sum() == 3 and (up | down)[~again].sum() == 0, RERUN
assert not keys(pages).isin(keys(moved[again])).any(), RERUN      # the report says none of the 30 teams was read again
claims += [f"approved reading {again.sum() + (moved.why == 'no 2025-26 page found').sum()} lists again", f"found a 2025-26 page for {again.sum()} of them, but the season of {word[keys(moved[again]).isin(keys(t[season_open | doubt])).sum()]} is still open. The new lists moved {(up & again).sum()} teams over the cap on the hometown count and {(down & again).sum()} the other way."]

rows = {"Every unknown hometown is foreign": (pct, "Unknown origins counted"), "Unknown hometowns split like known ones, by division, sport and gender": (pct, "Unknown origins filled"),
        "Weak lists left out": (part, "Weak"), "Indoor track left out, because it repeats the outdoor list": (part, "Indoor"), "Cross country, indoor and outdoor track counted as one team": (part, "Cross country")}
claims += [f"| {label} | {show(row(start))} | {n(row(start).places_over)} |" for label, (show, start) in rows.items()]
less = t.season_shown_by.isin(["project records", "April file"])
firm = (t.flag == "") & ~less & ~doubt
claims.append(f"| Weak lists, the {less.sum()} and the {doubt.sum()} lists in doubt left out | {n((over & firm).sum())} of {n(firm.sum())} ({100 * (over & firm).sum() / firm.sum():.0f}%) | {n(pd.to_numeric(t.places_over_on_hometown_count)[firm].sum())} |")
several = lambda column: "{}, {}, {} or {}".format(*(n(row(f"{x}% of")[column]) for x in (10, 20, 30, 50)))
claims += [f"| 10%, 20%, 30% or 50% of those with foreign hometowns are exempt | {several('teams_over')} | {several('places_over')} |",
           f"the matched count would be {n(f.matched_teams_over_if_whole_teams_are_exempt)} teams and {n(f.matched_places_over_if_whole_teams_are_exempt)} places",
           f"Of the teams over on the hometown count, {100 * top.head(4).sum() / top.sum():.0f}% play tennis, golf, soccer or basketball", f"{tennis.sum()} of {len(tennis)} teams would have been over on the hometown count, and about {n(cells.over_matched_to_ncaa['D2', 'tennis', 'Men'])} on the matched count",
           f"{['', 'one'][sport('football', 'Men').teams_over]} of {sport('football', 'Men').teams} teams would have been over, and in wrestling none",
           f"On the hometown count, {n(f.schools_with_a_team_over)} of {n(f.schools)} schools ({100 * f.schools_with_a_team_over / f.schools:.0f}%)"]

hoops = lambda year: int(ncaa[(ncaa.year == year) & (ncaa.division == "D1") & (ncaa.role == "student_athlete") & ncaa.sport_display.str.contains("Basketball")].n_international.sum())
assert .45 < 1 - hoops(2025) / 1838 < .5, RERUN      # "nearly half"
claims += [f"has {d1(main)} of Division I places over. The matched count has {d1(match)}, or {f.matched_d1_pct_places_over_if_whole_teams_are_exempt:.1f}% if it counts all or none of a team's foreign hometowns", f"when the yearly figures, added up over sports, had {form[2022, 'D1']:.1f}% and {form[2022, 'D2']:.1f}%",
           f"with 1,838 international players in Division I basketball in 2024-25, and the yearly figures have {n(hoops(2025))}.", f"as my hometown count does ({n(cells.foreign['D1', 'basketball'].sum())} in 2025-26)",
           f"For 2025-26 the yearly figures have {form[2026, 'D1']:.1f}% in Division I and {form[2026, 'D2']:.1f}% in Division II", f"On the rosters counted here {100 * d.foreign['D1'] / d.listings['D1']:.1f}% and {100 * d.foreign['D2'] / d.listings['D2']:.1f}% of places have a foreign hometown", f"the Division II share fell from {form[2022, 'D2']:.1f}% to {form[2026, 'D2']:.1f}%",
           f"With the 2024-25 figures it would be {n(match25.teams_over)} teams ({n(match25.D2_over)} in Division II), and with the 2022-23 figures {n(match23.teams_over)}."]

theirs = lambda k: f"{c.published_over[k]} of {c.published_teams[k]}"
ours = lambda k: f"{c.our_over[k]} of {c.our_teams[k]}"
line = lambda labels, keys: " | ".join(", ".join(f"{x} {show(k)}" for x, k in zip(labels, keys)) for show in (theirs, ours)) + " |"
by_division = lambda name: line(["D1", "D2", "D3"], [f"{name}_d1", f"{name}_d2", f"{name}_d3"])
lower = lambda name: line(["D2", "D3"], [f"{name}_d2", f"{name}_d3"])
big = p.loc["Indoor track left out"]
claims += [f"{c.published_over['power68']} teams, {n(int(c.published_places_over['power68']))} places | {n(big.teams_over)} of {n(big.teams)} teams, {n(big.places_over)} places |",
           ", ".join(f"D{i} {c.published_share[f'volleyball_men_d{i}_rosterwise']}" for i in (1, 2, 3)).replace("about ", "").replace("one-third", "a third") + " (rounded) | " + ", ".join(f"D{i} {c.our_pct[f'volleyball_men_d{i}_rosterwise']:.0f}%" for i in (1, 2, 3)) + " |",
           "men's soccer | " + by_division("soccer_men"), "women's soccer | " + by_division("soccer_women"), "men {} of {}, women {} of {}".format(*(c[x][k] for k in ("golf_men_d1", "golf_women_d1") for x in ("published_over", "published_teams"))) + " | men {} of {}, women {} of {} |".format(*(c[x][k] for k in ("golf_men_d1", "golf_women_d1") for x in ("our_over", "our_teams"))),
           "men's golf | " + lower("golf_men"), "women's golf | " + lower("golf_women"), "men's tennis | " + lower("tennis_men"), "women's tennis | " + lower("tennis_women"),
           "my tally of its list | " + line(["D1 men", "top-level women"], ["hockey_men_d1", "hockey_women"]), "hockey, 2025-26 | " + line(["top-level women"], ["hockey_women_2526"]),
           "fencing | " + line(["all divisions"], ["fencing_all"])]
rosterwise = c[c.index.str.endswith("_rosterwise")]
share = rosterwise.published_share.replace("about one-third", "33.3").str.extract(r"([\d.]+)")[0].astype(float)
assert len(rosterwise) == 23 and (share - rosterwise.our_pct).abs().max() < 4, RERUN      # "All are within four points of mine"

was, with_chart = p_old.loc["Indoor track left out"], p_old.loc["Corrected build, indoor track left out, shares by sport from the Breaking Strides chart"]
theirs68, places68 = int(c.published_over["power68"]), int(c.published_places_over["power68"])
claims += [f"my count is {theirs68 - big.teams_over:.0f} teams and {places68 - big.places_over:.0f} places lower", f"where it was {theirs68 - was.teams_over:.0f} teams and {places68 - was.places_over:.0f} places.", f"would explain about {n(with_chart.teams_over - was.teams_over)} teams and {n(with_chart.places_over - was.places_over)} places"]      # traced on the earlier file only
claims += [f"seven schools with {left.teams.sum()} teams, {left.teams_over.sum()} of them over on the hometown count, {left.teams_over['Simon Fraser']} at Simon Fraser and {['', 'one', 'two'][left.teams_over['Hillsdale']]} at Hillsdale",
           f"to the {n(main_old.teams_over)} in the table.", f"compared {len(pages)} teams at the limit or one over it with their roster pages, ten from each division and no weak lists. All {len(pages)} had the same counts"]
assert len(left) == 7 and left.teams_over.sum() == left.teams_over["Simon Fraser"] + left.teams_over["Hillsdale"], RERUN

claims += ["treats about half of those athletes (", "On the matched count it is about three schools in five.", "Ten more that size are under 10%.", "All are within four points of mine"]      # the assertions above test these four

text = re.sub(r"\s+", " ", (HERE / "report.md").read_text())
missing = [x for x in claims if x not in text]
rest = text
for x in claims:
    rest = rest.replace(x, " ")
assert not missing, "\n".join(["report.md lacks these statements, which come from the tables. If you did not edit report.md, check the SHA-256 of the roster file (README.md) and run count.py again."] + missing)
# the text outside the statements, as last read by a person or an agent
assert hashlib.sha256(rest.encode()).hexdigest()[:16] == "d4f58ebdd11a5313", "the text outside the statements has changed: read it, then put its new hash here: " + hashlib.sha256(rest.encode()).hexdigest()[:16]
print(f"report: {len(claims)} statements match the tables")
