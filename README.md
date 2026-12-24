# How many 2025-26 NCAA teams would have been over a 20% cap on international athletes?

Dharit Shah. Version 1.0, 24 December 2026. Read the [report](report.md) or its [PDF](report.pdf) (three pages).

The Protect College Sports Act, passed by Congress on 20 December 2026, would cap international athletes at 20% of each varsity team, or at one on a team of fewer than 10, from 1 July 2029. I applied the cap to the hometowns on 2025-26 rosters for 19,441 NCAA teams.

| Estimate | Teams over | Places over |
|---|---:|---:|
| Hometown count: every athlete with a foreign hometown counts as international | 3,621 (19%) | 15,368 (3.0%) |
| Matched count: about half of those athletes, picked at random, count as US nationals or green-card holders. The international share in nearly every division, sport and gender then equals the one that schools reported to the NCAA for 2025-26. The figures are averages over all possible picks. | 1,757 (9%) | 4,140 (0.8%) |

The last column adds up the athletes above each team's limit, and its percentage is of the 508,135 places on the lists. An athlete on two teams can count twice. The figure does not forecast how many athletes would lose a place.

The bill goes by nationality and permanent residence, which rosters do not show. I cannot tell which estimate is closer, and the true number could be above or below both. I made the matched count one of the two after seeing the first results. The cap is not in force, so no team is over it today.

![Share of teams over the cap by sport and gender, on both counts, for groups with at least 100 teams and at least 10% over on the hometown count](chart.png)

I used Claude Code, an AI tool, to write the code, run the checks and draft the text. It also compared 30 teams with their roster pages, and I have yet to recheck any of them by hand.

## Files

The count uses my [roster file](https://huggingface.co/datasets/dharits3/ncaa-college-athlete-rosters-2025-26), which has the athletes on each team's list and their hometowns, from the schools' sites. My first count under the rules below was on version 2.1.2. On 23 December Claude Code looked for the 2025-26 page of 646 lists whose season was wrong or not confirmed, and found one for 635. The report uses the recount with those lists, on version 2.1.3.

| File | What it is |
|---|---|
| `report.md`, `report.pdf`, `chart.png` | The report and its chart |
| `RULES.md`, `RECOUNT_RULES.md` | The rules for the count and for the recount. I wrote the counting rules before the first count under them, but after I had seen four earlier counts that read the hometowns in other ways. `RULES.sha256` has the hashes of both files. They were first published here, so for the earlier dates you have only my word. |
| `AMENDMENTS.md` | What changed after the first count, and by how much. Each section has the numbers as they were when it was written. Sections 6, 9, 10, 20 and 21 have figures that were added after the results were known. |
| `count.py`, `places.py`, `chart.py`, `check_report.py`, `ncaa_file.py`, `build.sh` | The code |
| `tables/team_table.csv` | One row per team. The columns are explained below. |
| `tables/summary.csv` | The scenarios, with the split by division. One row of the report is not in it: the one without the weak lists, the 571 lists with the weakest evidence for their season and the 13 whose season is in doubt. `check_report.py` adds that row up from the team table. The hometown count is `Main: known foreign hometowns`, and the matched count is `Exploratory: exempt share matched to NCAA demographics, 2025-26`. |
| `tables/by_division.csv`, `tables/by_sport.csv`, `tables/by_division_sport_gender.csv` | Teams, teams over and places over. `over_matched_to_ncaa` is the matched count. |
| `tables/comparison.csv`, `published.csv` | Other people's counts, typed from their pages, and mine beside them |
| `tables/power68.csv`, `tables/power68_by_school.csv`, `tables/power68_by_sport.csv` | The 68 schools of the ACC, Big Ten, Big 12 and SEC, without indoor track except in the row `All teams`. The file by school has only the hometown count, because the matched count cannot say which teams are over. |
| `tables/ncaa_share_by_division.csv`, `tables/ncaa_share_by_cell.csv` | The NCAA's international shares. In the second file `implied_exempt` is the part of the foreign hometowns that the matched count takes out, from 0 to 1. |
| `tables/facts.csv` | Single figures, most of them used in the report or in `AMENDMENTS.md` |
| `tables/season_shown_by.csv` | What shows that the lists are from 2025-26 |
| `tables/recount_changes.csv` | 666 lists that were read again, looked for, replaced or corrected for the recount, with the counts before and after |
| `tables/excluded_schools.csv` | The seven schools that are left out |
| `tables/hand_check_places.csv` | How I read the end of each hometown, where the roster file does not label the place US and at least three athletes have the same text |
| `page_check.csv` | 30 teams near the limit: the counts on their roster pages, made by Claude Code, and the counts here. `still_to_recheck_by_hand` marks the five that I plan to recheck. |
| `places.csv`, `place_fixes.csv` | Place names, and corrected readings of 466 hometown texts. Most of those texts are the hometown of one athlete, so the second file has the SHA-256 of each text and not the text. That keeps the texts out of web searches. It does not hide them from anyone who has the roster file. |
| `list_notes.csv` | Lists that are left out, flagged or in doubt. The eight left out and the 13 marked `in version 2.1.2 only` do not affect this count. |
| `lists_without_season.csv` | From the roster file: why each list whose link names no season counts as 2025-26, or, for 24 lists, why its season is not confirmed. `class_higher_than_elsewhere` is `yes` for two lists with an athlete who is in a lower class (a sophomore rather than a junior, say) on another school's 2025-26 list. That is weak evidence that the two lists show the 2026-27 team, and I do not count them as in doubt. Both teams are over on the hometown count, by three places each. |
| `corrected_lists.csv`, `version-2.1.2/` | Counts for 174 corrected lists, used only with version 2.1.2 of the roster file, and three tables from the count on that version. They are here as a record. Please use version 2.1.3. |
| `ncaa_demographics.csv` | International athletes and all athletes by division and sport, 2021-22 to 2025-26, added up from the [NCAA's spreadsheet](https://ncaaorg.s3.amazonaws.com/research/demographics/data/RES_DemographicsSpreadsheetSport.xlsx) for men on men's teams and women on women's teams. `year` is the year a season ends in. |
| `ncaa_participation.csv` | Men's and women's teams and their athletes in 2025-26, by division, for the 28 sports in the roster file, from the NCAA's [participation page](https://www.ncaa.org/what-we-do/research/sport-sponsorship-and-participation-data/) |

## Run it again

Download `data/ncaa_all_sports_rosters_2025-26_enriched.csv`, version 2.1.3, from the [roster file's page](https://huggingface.co/datasets/dharits3/ncaa-college-athlete-rosters-2025-26) into this folder. Its SHA-256 is `19d284f99ee1417581db5228e8212b3ef2bd8b68da862aa93526a4d17e0bc187`. Then run:

```bash
python3 count.py ncaa_all_sports_rosters_2025-26_enriched.csv
python3 check_report.py
```

The first command needs pandas, takes about ten seconds and writes both counts to `tables/`. It does not write `recount_changes.csv`, which was made from working files that are not here. The second compares 68 statements in the report with the tables. It also fails if any other text of the report has changed.

`sh build.sh ncaa_all_sports_rosters_2025-26_enriched.csv` does all of this, draws the chart and makes the PDF. It also needs matplotlib, pandoc, tectonic, pdfinfo and shasum. I used Python 3.12.10, pandas 2.3.1, numpy 2.2.6 and matplotlib 3.10.3.

`python3 ncaa_file.py SPREADSHEET` checks `ncaa_demographics.csv` against the NCAA's spreadsheet and needs openpyxl. The NCAA updates the file at that address every year. The one I used has the SHA-256 `28c32a7db28d63d6039bf7b1ab62d1a83b9c6261e356be8fc4654272246e4f04`.

## Figures that `check_report.py` does not test

- The 2%, the 12.8% and 7.4%, the 1,838, RosterWise's seven sports and MikkelGolf's 159 men's teams come from the pages linked beside them.
- `ncaa_file.py` prints the rise of "two or more races" from 4.8% to 9.5%, and the 6.6%. It stops if the Division I sheet does not end with the 72 repeated rows.
- The 175 lists from other files are the ones with a number in `replace_list_in` or `replace_next_year_in` in `samples/changes_v2.1.3_by_list.csv` on the roster file's page.
- `AMENDMENTS.md` has the 2,286 requests and 977 teams (section 11), the 140 lists (sections 16 and 19), and the 480 newer lists, the nine provisional members and the one team in eight (section 20). Section 21 has the 16 lists and the one list that probably show another season, the numbers on lists compared with other pages, and the one more place over on the earlier build. The 400 lists are 5% of its 8,120. The last table has the 3,564 of the first count.
- `RULES.md` has two of the five reasons for a weak list. Sections 5, 9 and 20 of `AMENDMENTS.md` have the other three.
- `place_fixes.csv` has a row for each of the 466 hometown texts, and `page_check.csv` has the team that was counted on a web archive copy. "About half" of the D2 and D3 tennis teams is 452 of 894, added up from `published_teams` and `our_teams` in `tables/comparison.csv`.

## Columns of the team table

The file is too large for GitHub's table view, so download it and open it in a spreadsheet. `school` has short names or initials, such as `South Fla.` and `SFA`. If you cannot find a school, search `roster_page` for the address of its athletics site. The seven schools in `tables/excluded_schools.csv` are not in the table. Neither are about 550 teams that the NCAA counts and my roster file does not have.

| Column | Meaning |
|---|---|
| `school`, `sport`, `gender` | The team |
| `season` | `2025-26`, or `not confirmed` for 24 lists |
| `season_shown_by` | What shows the season. `link`: the address of the list names it. The [roster file's notes](https://huggingface.co/datasets/dharits3/ncaa-college-athlete-rosters-2025-26/blob/main/samples/README.md) explain the other values. Blank if the season is not confirmed. |
| `season_in_doubt` | Why the season of 13 lists is in doubt although they count as 2025-26. Section 21 of `AMENDMENTS.md` has the reasons. It also names 13 other lists that did not fit a later page or the statistics. They count as 2025-26 too. |
| `division` | The level the team plays at |
| `conference` | As labelled in the roster file |
| `listed` | Athletes on the published list |
| `foreign_hometowns`, `unknown_hometowns` | Listed athletes whose hometown is outside the United States, and those whose hometown is blank or unclear |
| `limit` | 20% of the list rounded down, or 1 if the list has fewer than 10 |
| `places_over_on_hometown_count`, `over_on_hometown_count` | `foreign_hometowns` minus `limit`, never below 0, and whether that is above 0. An unknown hometown counts as not foreign, so a `False` can be wrong where `unknown_hometowns` is above 0. Both are blank if every hometown on the list is unknown. |
| `basis` | The same words in every row, so that a row copied from the table still says what it counts |
| `flag` | Why the list is weak, if it is. `many unknown hometowns`: at least 20% are unknown. `short list`: under half the median for the sport, gender and division, or a basketball list under 10. `season not confirmed`: the list may show another year's team. `men and women on one list`: the list has both teams. `one skiing discipline only`: the list has only the alpine or only the Nordic skiers. A semicolon separates two flags. |
| `counted_from` | `roster file` for every team in this version |
| `roster_page` | The page the list came from, or the school's front page for 386 teams whose list came from a data feed. If the address names no season, the page may show the 2026-27 team by now. |

The table goes by listed hometown, the higher of the two estimates. Hometown is not citizenship. On the matched count about half of the teams marked `True` would not have been over, but it cannot say which ones. No file here names an athlete, but the roster file does, with the listed hometown. On a small team the school's 2025-26 roster page is enough to see which athletes the counts refer to.

## Errors and removals

An athlete, a parent or guardian, or a school can ask for a hometown to be corrected or a listing removed. The email address is on the roster file's [correction page](https://huggingface.co/datasets/dharits3/ncaa-college-athlete-rosters-2025-26/blob/main/OPT_OUT.md). Use it for errors in this count too, and not a public comment on GitHub. You do not need to say anything about citizenship or immigration status. The count does not use it.

Taking a listing out of the roster file does not change this folder, because the counts are for version 2.1.3. The athlete stays in the team's number, without a name. If the hometown is one of the 466 texts behind `place_fixes.csv`, its SHA-256 stays there too. Say so if you want that changed as well.

## Licence and citation

The code is under the MIT licence (`LICENSE`). The report, the notes and the tables are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The NCAA's numbers and other people's counts come from the pages linked beside them, and neither licence covers them.

Shah, D. (2026). *How many 2025-26 NCAA teams would have been over a 20% cap on international athletes? A count based on hometowns* (version 1.0). https://github.com/Dharit13/ncaa-international-cap-2025-26
