# Changes made after the first count

The first count means the first run under `RULES.md`. That file lists four earlier counts that I already knew, and it has not been edited since the first count. Its hash is in `RULES.sha256`. I used Claude Code to write the code, run the checks described here and draft the text. The last section compares the first results with the current ones. Each of the other sections has the numbers as they were when it was written. The current ones are in the report and in the last column of the last table. Teams over means teams that would have been over the cap on the hometown count.

This is a copy of my working notes. I took out hometowns that only one or two athletes have, names of folders on my computer, some details of an earlier build of the roster file that I did not release, and sentences about files that are not here. That build, of 22 December, is called the corrected build below. The other drafts and builds are states of the roster file between versions 2.1.2 and 2.1.3. The build of section 21 was released as version 2.1.3. The others were not released, and the hashes of most of them are here for the record. Section 22 has the main differences between the files here and the ones I worked with.

`RULES.md` says "the rule we were asked to count". It means the 20% cap in the bill. Nobody outside commissioned this count.

## 1. Place names, 23 December 2026

The first count gave 3,564 teams over and 14,948 places over. I then checked the place readings by name, without looking at which teams they would move.

Some listings the file labels US were foreign: "Tbilisi, Georgia", "Toronto, ON, CA", "Kingston, Jamaica, WI" (West Indies) and a few single cases. The rules said a US label would stand. `place_fixes.csv` now lists the endings that override it, and 71 listings moved from US to foreign. Eight more moved to unknown because the text is one city name found in two countries.

Five endings read as foreign were wrong or unclear. The end of one club name, "SC", had been read as South Carolina.

Effect: 3,573 teams over and 14,988 places over. Nine teams were added and none removed.

## 2. Schools and divisions, 23 December 2026

Checks of the bill and the team lists found three more errors. None changes which teams are over.

- The US Military, Naval, Air Force and Coast Guard academies [are not eligible for federal student aid](https://nces.ed.gov/ipeds/pdf/IPEDS-Spring-2024-25-memo.pdf) (note 3), so a condition of that aid would not reach them. Their 98 teams are now left out. None was over.
- The public file marks 15 Division I teams as Division III: 13 at Saint Francis, which played 2025-26 in the Northeast Conference, and both basketball teams at Pacific. `count.py` corrects them. The corrected build, which `RULES.md` calls the private build, already has them right.
- One hometown in American Samoa was read as foreign.

Effect: still 3,573 teams and 14,988 places over, now of 19,450 teams. Division I goes from 2,174 of 6,842 teams to 2,177 of 6,780, and Division III from 407 of 7,997 to 404 of 7,961. The matched count goes from 1,814 to 1,795 teams.

`RULES.md` says I did not check the other schools' federal aid status. I have since compared them by name with the 2025 NCES directory, in the [Urban Institute's copy](https://educationdata.urban.org/api/v1/college-university/ipeds/directory/2025/). It marks none of them as outside the aid programs.

The comparison with published counts now uses every school in the file, because most of the published counts seem to leave none out. Read The Field calls its rosters US-based, so it probably leaves out Simon Fraser, which has one team in each of the two Division II soccer figures here.

## 3. Points about the bill that RULES.md leaves out

- It makes no exception for athletes already enrolled.
- It sets no separate penalty. The cap becomes a condition of the federal student aid agreement, and the [Department of Education can fine a school or end its part in the programs](https://www.law.cornell.edu/uscode/text/20/1094).
- Schools would report the international share of every team each year.
- It applies to any school in federal student aid, so it also reaches teams outside the NCAA.
- It does not define student athlete for this rule. Section 100 defines it for Title I of the bill as a full-time student making satisfactory progress, but the cap's words go into the Higher Education Act with their own list of definitions, which leaves it out. The bill also does not say whether redshirts and practice players count.
- It does not say whether cross country, indoor track and outdoor track are one team or three.
- A salary, scholarship or other financial help tied to athletic participation from a foreign Olympic or Paralympic committee makes an athlete international even if they are a US national or a permanent resident.
- Section 125(e) of the [Senate text](https://www.govinfo.gov/content/pkg/BILLS-119s4668es/html/BILLS-119s4668es.htm), which the House did not change, says para athletes without an athletic scholarship (the bill calls them walk-ons) do not count toward "any roster cap". Rosters do not show who they are.

## 4. Place names, second round, 23 December 2026

Two checks, run separately, read samples of the hometowns that `places.py` had called US or unclear. They agreed on every one that both listed. Most of the misread hometowns were foreign towns or provinces with no country, such as "Winnipeg, Man.", or misspellings, such as "Bogota, Columbia". `place_fixes.csv` gained 438 rows, now for whole texts as well as endings: 308 foreign, 104 US and 26 unclear.

- In these rows a bare city name is foreign only if the US Census gazetteer has no place of that name. "London" stays unknown. `places.csv` still reads ten such names as foreign. Eleven listings give only one of these names, and reading them as unknown would take two teams off the count.
- A text that names one US and one foreign place is unknown.
- `places.py` splits a text at commas, slashes and brackets and looks for a place name only at the end of each part. A part that starts with a class year, such as "Fr.", is skipped, or makes the text unknown if the rest of it is a place name. A text that starts with "Last School" is unknown. `RULES.md` describes this more loosely.
- Clemson's hometowns are in the `high_school` column of the public file. `count.py` reads them from there. Of its 388 blank rows, 205 now have a hometown.

Effect: 3,610 teams over, up from 3,573. Four of the added teams are at Clemson.

## 5. Lists, 23 December 2026

A check of the team lists against the corrected build and its review notes found lists that were copied, old or mixed.

- Seven teams are left out. Two are copies of another team's list, four show an old season and one is a club team. `list_notes.csv` has the reason for each.
- Some names appeared twice on one team, and `count.py` keeps one row. Western Carolina's men's cross country and track lists repeated the women's names, and those rows are dropped.
- Augustana (South Dakota) men's hockey plays in Division I, and the public file has it in Division II. "University of New England" and "New England" are one school.
- For 177 teams the counts came from the corrected build, which has not been released. It is used only where its counts differ from the public file's. The corrected list must also have dated evidence for 2025-26, fewer unknown hometowns, or at least three athletes more or fewer. Lists that lost their hometowns in the corrected build are skipped. A script applied that rule, and `corrected_lists.csv` has the counts. Fourteen of these teams moved to over and nine to not over.
- Lists that may be from 2026-27, or that have men and women together, are flagged and stay in. A basketball list under 10 is now flagged as short. The median for a short list is taken over every team in the file, including the seven schools left out.

Effect: 3,615 teams over, of 19,443.

## 6. Two estimates

The first draft gave a range of about 1,700 to 4,400 teams. Its ends were the 50% exempt share and the count with every unknown hometown foreign. Both were assumptions, and nothing in the data said either was likely.

The report now gives two named estimates. The hometown count is the main scenario. The matched count is scenario 7 in `RULES.md`, which that file calls exploratory. I chose it after seeing the results. The other scenarios are still in the report's table.

- The matched count compares the NCAA's share with foreign hometowns as a share of everyone listed, so an unknown hometown counts as not international. Against known hometowns only, it would be 1,728 teams.
- The NCAA's shares go by the school's own division, and mine by the level the team plays at. With the school's division the matched count would be 1,788 teams. The difference is mostly in ice hockey.
- It takes 49% of the athletes with foreign hometowns out at random. If they were bunched, with whole teams in or out, the same shares would give 1,889 teams and 7,920 places.

These figures use the 2024-25 shares. Section 10 has them for 2025-26.

Three scenarios were added at this point, after the rules were fixed: unknown hometowns split like the known ones for the same division, sport and gender, the matched count with the NCAA's 2022-23 shares, and cross country, indoor and outdoor track as one team. The last one uses the public lists, without the corrected ones. Sections 9 and 10 add one more each.

## 7. Comparison with other counts

- Breaking Strides counts track once in its chart of sports, so the 68 schools are compared without indoor track. The chart leaves out sports with fewer than 200 places, combined track and cross-country lists, spirit squads and old seasons.
- Its rule is the same as mine. Its table for SMU lists 16 teams, and `count.py`'s limit gives the nine teams and 33 places that it reports. On those teams it has 84 athletes with foreign hometowns, and my file has 66 for the season before.
- Its totals are about the size of mine. It has 10,772 places for the ACC, and 523, 553 and 524 places over at 70.5, 75.4 and 47.4 per 1,000 for the SEC, Big 12 and Big Ten. That makes about 36,600 places, against about 35,800 here. The figure is rough, because the Big Ten rate gives about 11,050 places and the page says no league has more than the ACC.
- `version-2.1.2/power68.csv` has the steps from my 509 teams and 1,864 places toward its 552 and 2,197. With missing teams added and blank hometowns filled, it is 533 and 1,952. With the shares by sport on its chart as well, it is 546 and 1,997. In that step athletes are picked at random. I could not trace the last 6 teams and 200 places. (24 December: these steps were not repeated after the recount, which gives 513 teams and 1,897 places for the same schools.)
- Its places over for each school are higher than mine at 50 schools, lower at 14 and the same at four, so the difference runs both ways, as it would between two seasons.
- Men's rowing is not in my file. At two of the 68 schools the current men's rowing pages would add two teams and 30 places. The page does not say if it counted them.
- Read The Field, MikkelGolf, The Hockey News and RosterWise were added. RosterWise gives rounded shares and has no rule for small teams.
- MikkelGolf's Division I figures allow one golfer or up to two tennis players at schools under the House settlement's roster limits, however long the list is. They are in `comparison.csv` and not in the report.

## 8. Rows that are not athletes, 23 December 2026

Six checks of the finished draft found more rows that are not athletes on a 2025-26 team. No team moves between over and not over on the hometown count.

- 111 rows of the public file are table headings such as "Event", "Capt." and "Ht.", each on a different team. Nine were dropped before, and now all are.
- Hofstra men's tennis had 13 rows from a 2011-12 list. The team now has 7 listed.
- Colby women's rowing is left out, because the page shows the men's crew. That makes eight lists left out and 16 flagged.
- Two athletes on Beloit men's hockey share a name. Both are now counted.
- 45 rows of `place_fixes.csv` had an athlete's class year or school in them and are gone. A rule in `places.py` reads such texts. One hometown moved from foreign to unknown.
- 174 teams now use a corrected list. For three of the 177, a heading was the only difference.
- Links to the wrong season for Old Dominion women's lacrosse and Purdue volleyball are corrected in the team table, and links to a Penn State data feed now open the school's front page.

Effect: 88 lists changed length, almost all by one. There are still 3,615 teams over, now of 19,442. Places over go from 15,267 to 15,274.

## 9. Lists whose link names no season, 23 December 2026

The report did not say that some links in the file name no season. A school's roster page moves on to the new team every year, so those lists may be from 2026-27.

- 2,948 of the lists counted have a link with no year in it, and 939 of them are in basketball. The file's [basketball notes](https://huggingface.co/datasets/dharits3/ncaa-college-athlete-rosters-2025-26/blob/main/by_sport/basketball/CODEBOOK.md) say that those pages had moved on to 2026-27 and that the lists were collected again from pages for 2025-26. In the corrected build 78% of the freshmen on them have 2025-26 statistics, against 79% of the freshmen on the other basketball lists.
- The file has no record of a second collection for the other 2,009. They are now weak lists, and the team table gives their season as `2025-26 or 2026-27`.
- Athletes who are on two schools' lists show that some lists have moved on. On 61 of the 2,009, most such athletes are in a higher class than on the other school's list, whose link names 2025-26. An athlete on two dated lists usually has the same class on both (45 of 58).
- Four more basketball lists are flagged because two or more athletes on them are in a higher class than at another school: Western Michigan, Penn State and Millersville men, and Memphis women. No dated list has two such athletes.
- With the average result of the other lists in the same division, sport and gender, those 2,009 would bring the hometown count to 3,579 teams and 15,214 places. The season therefore has more effect on single teams than on the total.
- The hand check draws on lists that are not weak, so it has 30 new teams.
- `hand_check_places.csv` now counts athletes. It counted listings before, so the hometown of one runner on three track lists could appear in it.
- `count.py` no longer stops if a school asks for a whole list to come out of the file.

Effect: none on the two estimates. Weak lists go from 1,205 to 2,993. Without them, 2,884 of 16,449 teams would have been over.

## 10. NCAA shares for 2025-26, 23 December 2026

`RULES.md` sets the matched count to the NCAA's 2024-25 shares. The NCAA's [spreadsheet by sport](https://ncaaorg.s3.amazonaws.com/research/demographics/data/RES_DemographicsSpreadsheetSport.xlsx) also has 2025-26, the season of the rosters, and the matched count now uses that. I made the change after seeing the results with the older shares.

- The file was last changed on 18 December 2026, and I downloaded it on 23 December (756,013 bytes, SHA-256 `28c32a7db28d63d6039bf7b1ab62d1a83b9c6261e356be8fc4654272246e4f04`). The 537 rows I already had for 2021-22 to 2024-25 are the same in it. The 135 rows for 2025-26 are new.
- Its Division I sheet ends with 72 rows left over from the All Divisions sheet (1117 to 1188), and the stunt rows above them (1103 to 1116) have no sport name or a wrong one. Read as it stands, the sheet gives Division I too many athletes in women's water polo, wrestling and stunt. `ncaa_file.py` corrects for this. The three divisions then add up to the All Divisions sheet for every sport and year.
- The share that schools report for Division II was 6.1% in 2021-22, 4.2% in 2024-25 and 3.5% in 2025-26. These shares count men on men's teams and women on women's teams, added up over sports. The file does not say why the share fell. Over the same years the share reported as two or more races went from 4.8% to 9.5% there, so a change in how schools report may be part of it. These totals do not show that. Two or more races also rose in Division I, from 6.1% to 8.5%, where the international share went from 7.2% to 6.7%, and in Division III, from 3.9% to 4.8%, where the international share rose from 1.3% to 1.7%. `ncaa_file.py` prints the shares for 2021-22 and 2025-26, and the 4.2% is in `tables/ncaa_share_by_division.csv`. Added up as they stand, with men and women in every sport and the repeated rows, the sheets give 6.6% for Division I in 2025-26. (Corrected on 24 December: see section 20.) The matched count for Division II goes from 475 to 380 teams, and 71% of that fall is in tennis, soccer and golf. Division I goes from 1,154 to 1,179, and Division III from 165 to 194.
- With the 2025-26 shares, the figures in section 6 become 1,687 teams against known hometowns only and 1,744 teams with the school's division. With whole teams in or out they become 1,858 teams and 7,697 places, and 2.7% of Division I places would be over on average, against 1.6%. The matched count now takes out 50% of the athletes with foreign hometowns.
- In two small groups, Division I women's skiing and Division II men's ice hockey, the NCAA share is above the hometown share, so nobody is taken out there.
- I had cited a [2023 NCAA report](https://web.archive.org/web/20250201145944/https://ncaaorg.s3.amazonaws.com/research/demographics/2023RES_ISATrendsDivSprt.pdf) from a copy on another site. I opened the archived original on 23 December (986,606 bytes, SHA-256 `7764d32c68acfd8f4e49dd7b901a0d8f44e1a5662a2587b4df8c3e5ffaab3bb2`), and its 12.8% for Division I is right. It also has 7.4% for Division II. It goes by the home address an athlete gave when registering with the NCAA, or by an earlier high school abroad, and covers first-year athletes who had not transferred. It has no figures for Division III, where it says the yearly data is the only source. It says the yearly figures are lower than its own and gives two possible reasons. The groups differ, for example in Division I, where its athletes are mostly on scholarship. Or whoever enters an athlete in the yearly data picks a race, because international is one of the race and ethnicity options there. If the yearly figures miss international athletes in a division, the matched count there is too low. In 2021-22 the two measures had 7.4% and 6.1% in Division II. In 2025-26 the yearly figure is 3.5%, and 9.3% of the places counted here have a foreign hometown. The 7.4% is for first-year athletes and the 9.3% for all places, so part of the wider gap may come from that.

Effect: the matched count goes from 1,794 to 1,753 teams and from 4,327 to 4,119 places. The hometown count is the same.

## 11. Roster pages requested on 23 December 2026

From about 10:18 to 10:36 New York time on 23 December, one of the agents that Claude Code ran to check the numbers requested roster pages from school sites. I had ruled out new scraping for this study. Claude Code wrote the agent's instructions, which allowed reading public pages and did not mention that rule. It stopped the agent when it saw the requests.

- The results that the agent saved show at least 2,286 requests for 977 teams at 505 schools. Of these, 1,688 returned a page and 598 failed, 588 of them because there was no page at the address and six because a site refused more requests. Some runs saved nothing, so the full number is higher.
- The requests identified themselves as Safari on a Mac and did not say that they came from a script. The scripts did not check the sites' `robots.txt` files.
- Names were compared in memory. The saved results have counts for each team and no names.
- The agent checked all 599 golf and tennis lists whose link names no season. It looked for each list's names on the school's current page and on its 2025-26 page. A list is closer to 2026-27 if at least 75% of its names are on the current page and a smaller share is on the 2025-26 page.

| Sport | Closer to 2026-27 | As close or closer to 2025-26 | Not settled | All |
|---|---:|---:|---:|---:|
| Golf | 148 | 176 | 17 | 341 |
| Tennis | 91 | 155 | 12 | 258 |
| Both | 239 | 331 | 29 | 599 |

- For 238 of the 239 lists the current page was for 2026-27, and for one it showed no season. The medians were 100% of a list's names on that page and 68% on the 2025-26 page. On 90 of the 331 lists the two shares were the same.
- On the hometown count 140 of the 239 teams would have been over. Those results may be for the 2026-27 team.
- Of the 29 lists not settled, 21 had only a current page. For six neither page had 75% of the names, and for two no page opened.
- It also sampled other sports, with too few lists to give a rate.

This result is why section 9 looks at links with no season. The figures in section 9 come from the file and the corrected build. The report uses one figure from the pages, the 239 of 599 lists. No list was replaced, and the team table still gives `2025-26 or 2026-27` for all 599.

Other checks opened pages one at a time at about two dozen schools and tested that the links in the hand check open.

Effect: none on either estimate.

## 12. Ready for a recount, 23 December 2026

On 23 December I approved collecting 646 lists again whose season is wrong or not confirmed. `RECOUNT_RULES.md` has the rules for counting again with the new lists. It was finished before the recount, and its hash is in `RULES.sha256`. (24 December: its first line says that no new list had been counted. That is not exact. As it says further down, an agent had already printed new hometown counts for 15 of the lists that morning.)

- `count.py` can now read a version of the roster file that has such lists. It takes the season from the file, and the test on the link in section 9 is only for version 2.1.2.
- On the dataset draft of 23 December, which has no new list, it gives the same 3,615 and 1,753 teams. A second script, written from the rules by an agent that had not yet read `count.py`, has the same counts for all 19,442 teams.
- That draft has 2,181 weak lists against 2,993 here, because it confirms the season of many lists whose link names none. Without the weak lists 3,089 of 17,261 teams would have been over there, against 2,884 of 16,449 here. This row can therefore move with the season labels alone.

Effect: none on either estimate.

## 13. Thirty teams compared with their roster pages, 23 December 2026

`page_check.csv` lists 30 teams near the limit that I meant to compare with their roster pages by hand. On 23 December I asked Claude Code to do it. It opened the pages one at a time in Chrome on my computer from 14:31 to 14:39 New York time, and no site refused. It counted every page first and compared the counts with the study's numbers afterwards. It had seen those numbers earlier that day, and it knew that every team is at the limit or one over, so this was not a blind count. Rule 9 of `RECOUNT_RULES.md`, written before this, calls the 30 teams the hand check. It applies to this comparison and to the five teams left to recheck.

- All 30 teams had the same number of athletes, foreign hometowns and blank hometowns on the page as in the study. Together they list 437 athletes with 82 foreign hometowns and four blanks. On the page as in the study, 22 teams are at the limit and eight are one over.
- Two agents that Claude Code ran also sorted the 390 different hometown texts into US and foreign, without seeing the teams or the study's numbers. They agreed with each other on every text, and for every team their sorting gives the same number of foreign hometowns as the page count. One text is only the name of a town, and all three readings counted it as foreign.
- For Azusa Pacific men's outdoor track and Chowan men's basketball the link in the study now opens the 2026-27 team. Chowan's 2025-26 page is still on its site. Azusa Pacific's is not, so that team was counted on the web archive's copy of 14 July 2026, which the project had saved on 22 December. The links for five more basketball teams name no season, and for those Claude Code opened the 2025-26 page.
- The sample has ten teams from each division, all at the limit or one over, and leaves out weak lists. It says nothing about the weak lists. Errors in about 13% of teams like these, or in about a quarter of those in one division, would still be consistent with no difference in 30. (Corrected on 24 December: see section 20.)
- `tables/hand_check_places.csv` lists 417 hometown endings and how I read each one. Two other agents sorted them without seeing that reading. Both agreed with all 319 read as foreign and all 53 read as US. Of the 45 left unclear they would read 23 as US and two as foreign, "London" and "Valencia", which seven athletes have. Those two stay unclear, because the US has places with the same names (section 4). (24 December: that was an older version of the table, see section 20.)
- Claude Code also wrote the counting code, so this is not an independent check. Five of the teams, picked at random, are left for me to recheck by hand. I have not done that yet.

That file has the counts for each team and no names.

Effect: none on either estimate.

## 14. A test on an unfinished draft, 23 December 2026

To see whether the 30 teams of section 13 keep their counts in the next version of the roster file, Claude Code ran `count.py` at 14:43 and again at 14:57 on the dataset draft written at 14:39 (SHA-256 `4c6438407d46a995a64e8aaf5f56adc947b4ff515e8180c97a477162e1e005f1`). It noticed only afterwards that the draft already had new lists for some of the 646. It looked at the 30 teams, which had the same counts, and has not opened the rest of the output.

The lists were still being collected then, so this is not the recount that rule 1 of `RECOUNT_RULES.md` describes. That will be the first run on the first version that is reported as finished and passes its checks. (24 December: rule 1 asks for the first version that has the new lists and passes its own checks. That it also has to be reported as finished is how I read the rule.)

Effect: none on either estimate.

## 15. The recount, written before the run, 23 December 2026

This section was written at 22:16 New York time, before `count.py` was run on the new file.

- The file is the build that another Claude Code session, which corrects the roster file ("the dataset session"), reported as finished at 17:05 on 23 December, `ncaa_all_sports_rosters_2025-26_enriched.csv`, SHA-256 `0c1fbe2ebd5afbf5275f1d43a9b6c26d21c6ce30f54736ed17bccb4cfebcc309`. It has 513,523 rows on 19,595 teams, and new lists for 636 of the 646. Claude Code ran the build's own check script again tonight, and it passed.
- A newer build from 21:55 has other season labels on 43 rows, which are three lists, and is otherwise the same. Rule 1 takes the first build. The newer one cannot change which teams are over, only which lists are weak.
- `count.py` has not changed since 14:18. Its SHA-256 is `9518db2f1e1b4954870a0718ff4549e153d1636dcc35d9e76edb38c60d9f5de6`.
- Rule 7: six hometown texts are new in this file and could not be read. Two are foreign and one is in Kentucky. The other three stay unknown, because the US Census gazetteer has places with these names. They were read without the teams. `place_fixes.csv` has the three readings, and its SHA-256 is now `9826e705d459f07278608ef6d09dd7e274ed3da8a88c120bef805e8964ef4c5f`. I also looked at the 227 other new texts, again without the teams, and changed nothing.
- The recount is not blind. The dataset session ran an older copy of these rules on the same build to check its files, and wrote down 3,621 teams and 15,369 places over. Claude Code read that at 17:08.
- For rule 8, the lists that changed fall into four groups: the 646, seven lists that were replaced from files, eight track lists at American and Marquette that lost 52 rows of 2026-27 athletes, and everything else. Each group gets its own line.

## 16. The result of the recount, 23 December 2026

The run started at 22:16 New York time and took ten seconds.

- The hometown count is 3,621 teams and 15,370 places, against 3,615 and 15,274 before. The matched count is 1,757 teams and 4,145 places, against 1,753 and 4,119. Both are for the same 19,442 teams.
- For rule 8, the lists that changed since the count on version 2.1.2:

| Lists | Counted | Counts differ | Moved to over | Moved to not over | Places over |
|:--|--:|--:|--:|--:|--:|
| Read again from the 2025-26 page | 634 of 636 | 353 | 18 | 12 | +96 |
| Among the 646, but no 2025-26 page found | 10 of 10 | 0 | 0 | 0 | 0 |
| Replaced from files | 6 of 7 | 1 | 0 | 0 | 0 |
| American and Marquette track, 52 rows taken out | 8 of 8 | 8 | 0 | 0 | 0 |
| All others | 18,784 | 0 | 0 | 0 | 0 |

- The three lists that are not counted are at the Air Force and Military academies. The lists behind the 174 corrected counts are now in the roster file, and 168 of them have the same counts as before. The other six are among the 636. `tables/recount_changes.csv` has the same comparison for the build of section 21.
- Without the three new place readings of section 15 there would be 15,369 places, which is what the dataset session had found.
- Weak lists go from 2,993 to 1,171, almost all because the roster file now confirms the season of the others. The row without weak lists goes from 2,884 of 16,449 teams to 3,501 of 18,271 for the same reason. The season of 22 lists is not confirmed. For 540 it rests on the project's records of how the lists were collected (367), the roster pages requested on 23 December (141) or other lists on file (32), and for 47 Division I basketball lists on a file saved on 16 April 2026.
- The 30 teams of section 13 have the same counts as before. None of them was read again, so that check does not cover the new lists.
- On the newer build of 21:55 every count is the same, with 23 lists whose season is not confirmed and 1,172 weak lists. That file was replaced later in the evening. The one of 22:41 (SHA-256 `5658fc941b2cf2c14e7d8495cee5dabf5e46d07e366bd1198b8a03f65ffee61a`) has 23 fewer rows, all of them repeats on three lists. The hometown count is the same, and the matched count is 1,757 teams and 4,142 places.
- With the new `place_fixes.csv`, version 2.1.2 still gives 3,615 and 1,753 teams.
- Section 11 says that neither estimate uses the roster pages that were requested that morning. That no longer holds. The report also no longer gives the 239 of 599 lists, and the team table marks only 22 lists as `2025-26 or 2026-27`. The dataset session used the saved results to choose golf and tennis lists to read again, and as the evidence for the season of 141 lists that were kept.
- The report compares the 68 schools with Breaking Strides in steps that need the corrected build. Those steps stay on version 2.1.2 (rule 10).

`count.py` was not changed between the run and this section. Section 17 has one correction made later, and the report uses the corrected figures.

## 17. A second count, and 24 athletes who were listed twice, 23 December 2026

Another Claude Code agent wrote its own place reader and its own count from `RULES.md`, `RECOUNT_RULES.md` and this file before it opened the code. It had seen the totals. From the written rules alone it had 3,620 teams and 15,369 places, and the same counts as `count.py` for 19,429 of the 19,442 teams. The other 13 teams differ in how 63 hometowns are read, because this file left out two rules of `places.py`. With those two rules all 19,442 teams agree.

- The first rule: when a text starts with a class year and has a comma, `places.py` reads the longest place name at the start of the part after the first comma, as in "Fr. Dayton, OH Example HS". It decides 48 listings on 12 teams.
- The second rule: a text that starts with "Last School" is unknown even if the file labels it US. It decides 15 listings on one team. (24 December: it also decides a sixteenth there, which is labelled international. In the build of section 21 the words are gone from the file, so the rule decides nothing.)
- Three more points were not written down. A row of `place_fixes.csv` applies to a whole text or to its last two parts. If several place names fit the end of a part, the longest one counts. When cross country, indoor and outdoor track are counted as one team, a runner counts once per school and gender, matched by name, with the first listing that has a readable hometown.
- The second script of section 12 used `places.py`, so it was no check of how hometowns are read.

The agent also found that Howard men's and women's tennis and Pacific men's golf list 24 athletes a second time, by last name only. `count.py` compared whole names and counted them twice. It now counts each of them once. No other list in the file has such rows.

| | Teams over | Places over | Matched count | Matched places | Places on the lists |
|:--|--:|--:|--:|--:|--:|
| Recount as first run (section 16) | 3,621 | 15,370 | 1,757 | 4,145 | 508,209 |
| With each athlete counted once | 3,621 | 15,369 | 1,757 | 4,141 | 508,185 |

- No team moves between over and not over. The change is the last line that rule 8 asks for: three lists, one place fewer.
- Version 2.1.2 has the same 24 rows. With the correction it gives 3,615 teams and 15,273 places, and 1,752 teams and 4,116 places on the matched count. The report's row "All, before the recount" and the folder `version-2.1.2/` keep the figures from before, 15,274, 1,753 and 4,119.
- The dataset draft of 22:41 (section 16) no longer has 23 of the 24 rows. The corrected `count.py` has the same counts for every team on that draft and on the file counted here.
- The SHA-256 of `count.py` is now `1eaf18165c1e37a0620424785b903f6368f5beaa36bf2968689bfe4f163c7d77`. The row of `summary.csv` that was called "public file as it is" is now called "roster file as it is", because the file counted is not public.

Effect: one place fewer on the hometown count and about three on the matched count.

## 18. A check of the lists that were read again, 23 December 2026

Another Claude Code agent compared the 636 new lists with their saved pages, with version 2.1.2, with other lists and with the season menus of the pages. Every athlete on the lists is on the saved page, and the agent found no error on the 30 teams that moved. It found one list with the wrong season and four smaller points.

- Georgia Tech softball shows the 2026-27 team. The collection opened the page that the school calls "2026", and the school also has one called "2025-26", which has not been opened. The five seniors of version 2.1.2 are gone from the new list, and ten athletes are new. Rule 4 would keep the old list. Neither list has a foreign hometown, so the new one stays, and `count.py` now marks its season as not confirmed. A 2025-26 page was therefore found for 635 of the 646 lists.
- Nebraska women's beach volleyball may show the 2026-27 team. The page is called "Beach Volleyball 2026", but nine of the 13 athletes who are also on the school's volleyball list of October 2025 are a class higher on it. `count.py` marks this season as not confirmed too. The team is not over.
- The roster file keeps the hometown of version 2.1.2 for an athlete who was already on a list. For 155 entries the saved page has another text. One of these differences changes whether the place is in the US: with the page's text, one Division III men's tennis team would be over by one place. The files do not show which text is right. The count uses the roster file. (24 December: there are two such differences. With the page's text a Division II women's tennis team would be over by one place, not two.)
- On 14 of the new lists, 17 hometowns are unknown in the roster file although the saved page shows a US place. Some are blank, some hold a class, and some are cut short, such as "Good" for "Goodyear". Other lists have such texts too. They stay unknown, like any town without a state. By the agent's count the row "Every unknown hometown is foreign" is about eight teams too high because of them. (24 December: in the build of section 21, 14 hometowns on 13 of these lists are no longer unknown. That takes two teams off the row.)
- Of the 47 ski lists, 18 come from a page for alpine or for Nordic skiing only. Six of these, at Bates, Clarkson and St Lawrence, are at schools that have a page for the other kind too, so they are probably not the whole team. Clarkson and St Lawrence men are over, by three places together. Version 2.1.2 had as many athletes on each of the six.

The season is now not confirmed for 24 lists, and 1,172 lists are weak. The SHA-256 of `count.py` is `d6ebe77d35b4eedb785c76163b80e241d45d39ed7afcdde1cc6efbdac028d5d0`.

Effect: none on either estimate.

## 19. The season of three more lists, 23 December 2026

After the build that is counted here, the dataset session changed the season of three lists. Claude Code compared them with the schools' 2026-27 pages, which the project saved on 22 December, and agrees. It opened no web page for this. The three changes are now in `count.py`, and the file counted is the same.

- Millersville men's tennis probably shows the 2026-27 team. All six athletes who are also on the later page are in the same class there. The roster page requested on 23 December had eight of the nine names for 2025-26, but the classes were not compared. The team is over, by seven places.
- Lander women's rugby probably shows the 2024-25 team. All eight athletes who are also on the later page are two classes higher there. The list has no foreign hometown.
- South Carolina women's basketball shows the 2025-26 team. Six of the seven athletes who are also on the later page are one class higher there. The team is over, by one place.

The season is now not confirmed for 25 lists, and 1,173 lists are weak. Of the 25, 17 probably show the 2026-27 team. The two new ones among the 17 are Millersville and Miami (FL) women's basketball, where all eight athletes are on the later page, at least seven of them in the same class. Because Lander's list is probably older, the team table now has `not confirmed` in place of `2025-26 or 2026-27`, and the flag is `season not confirmed`.

Without the weak lists there are 3,501 teams over of 18,269, by 15,085 places. Before, it was 3,501 of 18,270 and 15,091. The season of 540 lists rested on the evidence in section 16. It is 539 now, because Millersville was one of the 141. The SHA-256 of `count.py` is `762854df2beff1dd3d7c725cbb516a1203e05ee1944a7fec4f2c474497b3e8c1`.

Effect: none on either estimate.

## 20. An audit, and figures added after the results, 24 December 2026

Claude Code agents that had not worked on this study audited it as it was at 23:43 on 23 December. They rebuilt both estimates, every table and the chart from the data and got the same numbers. They also listed 39 things to correct or explain. This section has what changed because of them. Its figures are from the later build of the roster file that section 21 describes. The audit changed neither estimate.

### Computed after the results were known

`count.py` writes these figures, or the numbers they come from, to `tables/facts.csv` and `tables/season_shown_by.csv`. `RULES.md` has none of them.

- The matched count gives every athlete with a foreign hometown in one division, sport and gender the same chance of being international. The NCAA shares do not say which teams the international athletes are on. `count.py` now also gives the athletes on teams over the limit on the hometown count twice, three times and half the odds of the others, with the same expected number of international athletes in each group. With twice the odds it is 1,931 teams and 4,687 places, with three times 2,033 and 5,030, and with half 1,600 and 3,691. With equal odds it is 1,757 and 4,140.
- The matched count takes out 45% of the foreign hometowns in Division I, 63% in Division II and 46% in Division III.
- The NCAA's [participation file](https://www.ncaa.org/what-we-do/research/sport-sponsorship-and-participation-data/) of October 2026 has 20,007 men's and women's teams and 551,065 athletes in these 28 sports for 2025-26. `ncaa_participation.csv` has its numbers by division, sport and gender. I left out mixed teams. The SHA-256 of the NCAA's workbook is `87851568b785bc55151dafa6fd0dba580f0311d80c2423f9692567d98a2e1206`.
- The NCAA counts active members only. In September 2025 it [listed ten provisional members](https://ncaaorg.s3.amazonaws.com/research/sportpart/2025-26RES_NCAAMembershipBreakdown.pdf), and nine of them have 134 teams in the roster file. The other 19,461 teams are 546 fewer than the NCAA has. By division, sport and gender 574 are missing, because the file has 28 more than the NCAA in seven groups. 21 of the 28 are women's beach volleyball and equestrian teams in Division III, where the NCAA's workbook has none. At the rates of their groups the 574 would add 119 teams to the hometown count and 61 to the matched count.
- In most groups the lists are shorter than the average squad that schools reported. If every list in those groups grew by the ratio of the average reported squad to the average list, both without provisional members, and all the added athletes had US hometowns, 3,489 teams would be over on the hometown count. That is 132 fewer.
- On the hometown count 803 teams are over by one and 1,087 are at the limit. One US athlete more or fewer would change the result for 348 of them (184 and 164).
- The links of 2,400 lists name no season, on 25 of them only the links of some athletes. 669 of those teams are over on the hometown count. `lists_without_season.csv` comes with the roster file and gives for each the reason why it counts as 2025-26, or why its season is not confirmed (20 of them). The team table now has it in `season_shown_by`, and `tables/season_shown_by.csv` adds it up. The evidence is weakest for 571 lists: the project's records of how the lists were collected, the requests of section 11 or other lists on file (539), and the file of 16 April 2026 (32). Section 16 had 47 lists on that file. The other 15 now rest on the school's 2026-27 page, where most of the athletes who are on both are a class higher.
- 98 lists are more than two and a half times as long as the median for their division, sport and gender, 51 of them in cross country. I have not checked them.

### Changed in the tables and the report

- In the team table `places_over` is now `places_over_on_hometown_count`, and `would_have_been_over` is `over_on_hometown_count`. A new column, `basis`, says in every row that the count goes by listed hometowns. The column that counted unknown hometowns as foreign is gone, because every team with no known hometown was over in it.
- The six ski lists of section 18 that show one discipline have a flag and count as weak.
- The report's row "All, before the recount" is now called "All, on version 2.1.2 with 174 corrected lists". Its figures are the same.
- The report says that about 480 lists of version 2.1.2 are a season newer. That comes from the release notes of the roster file, which have at least 482: 225 in golf, 168 in tennis, 75 in basketball and 14 in other sports.
- The NCAA has a third figure for international athletes. Its [article of 18 March 2025](https://www.ncaa.org/news/march-basketball/media-center-march-madness-across-the-world-ncaa-basketballs-global-impact/) gives 1,838 international players in Division I basketball in 2024-25 (888 men and 950 women). The yearly figures have 992 (472 and 520), and 1,155 for 2025-26. The article does not say who counts as international. If it goes by home country, both can be right only if nearly half of those players (46%) are US nationals or green-card holders. The article also has a note about statistics files and players who competed. The note is beside the tournament figures, and the article does not say if it holds for the 1,838 too.
- `published.csv` has 17 more rows, with RosterWise's shares for baseball, lacrosse, soccer and women's volleyball, read on 24 December. Its baseball and lacrosse pages give one decimal, so section 7 is right about rounded shares only for the other sports. All 23 of its shares are within four points of the ones here. Of the shares given as a number, the one for Division II women's lacrosse differs most in proportion, 8.1% against 5.7%.
- The coach's golf figures come from AmateurGolf and EssentiallySports, which do not give the coach's counting rule. `published.csv` now has "not stated" for both.
- The report gives the date and time when the bill's status was read. `RULES.md` still has the status of the day it was written.

### Corrections to earlier sections

- Section 10 gave 6.2% for the Division II sheet as it stands in 2021-22, beside 6.1% for athletes on teams of their own gender. Both are 6.15% (8,099 of 131,688 and 8,096 of 131,664), so the pair was taken out.
- Section 13 said that errors in up to about 10% of teams would be consistent with no difference in 30. That holds for 30 teams drawn from all divisions together. This sample has ten from each division, and all the errors could be in one division. If that is Division I, errors in about a quarter of its teams like these, or in about 13% of all teams like these, would still be consistent with no difference in 30.
- Section 13 did not say how the 30 teams were drawn. They were picked at random with pandas, `sample(10, random_state=20261223)` in each division, from 1,517 lists. Those are the 1,519 that were at the limit or one over it and not weak before the recount, less two at Northwood, whose links no longer open. Valley Forge was left out for the same reason and had none. Fewer lists are weak now. Of the 1,759 that are at the limit or one over it and not weak today, 247 could not have been drawn.
- Section 13 says that two agents read 417 hometown endings. Those are the ones in the table on version 2.1.2, which is not here. `tables/hand_check_places.csv` has 346. 74 are gone. 18 of them were a class year in the wrong column, ten of these with a major or a playing hand, and the roster file labels the places of nearly all the others itself. Three are new, for 55 athletes together: Georgia (the country), CA for Canada and WI for the West Indies. I read them as foreign. The two agents did not see those three. `count.py` also no longer reads Clemson's hometowns from the high-school column, because the new file has them in the right one. No count changes with that.

### Five lists whose season looked doubtful

When the lists to read again were chosen, those of version 2.1.2 for Cincinnati women's tennis, Clemson men's golf, Clemson women's tennis, Prairie View women's golf and Rice women's golf were marked as 2026-27. The pages read since then are for 2025-26, yet every athlete on both lists is in the same class on both. On the other lists marked that way nearly every such athlete is a class lower on the 2025-26 page. So either the mark was wrong or the page showed the wrong squad, and the audit found nothing on file that says which. The schools' own 2026-27 pages do. Claude Code saved them on 22 and 23 December. Of the athletes who are on both and can be compared, 6 of 6, 4 of 5, 5 of 5, 4 of 4 and 3 of 3 are a class higher there, in the order above. The five lists counted here are therefore for 2025-26. On the hometown count four of them are over, by three, three, five and one places.

On two more lists, Miami (FL) women's soccer and Purdue women's tennis, most classes are also the same. Their squads are not the ones on the earlier lists, so the roster file takes them as 2025-26. It leaves the class blank for the athletes who are on both lists, 15 of 27 and 4 of 8. Both teams are over on the hometown count, by one and three places. I do not count the two among the lists in doubt.

Effect: none on either estimate.

## 21. A later build of the roster file, 24 December 2026

The report now uses a later build of the roster file, with SHA-256 `19d284f99ee1417581db5228e8212b3ef2bd8b68da862aa93526a4d17e0bc187`. Rule 1 of `RECOUNT_RULES.md` asks for the first version that has the new lists and passes its own checks. I took that to be the first build reported as finished, and sections 16 to 19 have the count on it. This section departs from the rule, because the count should go with the file that is meant to be released. I knew the results when I decided this. The main numbers are now 3,621 teams and 15,368 places on the hometown count, and 1,757 teams and 4,140 places on the matched count. On the first build they were 3,621 teams and 15,369 places on the hometown count, and 1,757 teams and 4,141 places on the matched count. Besides the three builds of section 16 I counted four more before this one, with SHA-256 beginning `1912feef`, `701a5ee7`, `f6f7fa6b` and `0e5e5f45`. They gave the same numbers of teams over. The hometown count had 15,369 places on the first of them and 15,368 on the others, and the matched count had 4,141 on all four.

- Georgia Tech softball has the list of version 2.1.2 again (section 18). Most of its athletes who are also on the school's 2026-27 page are a class higher there, so the roster file gives the list as 2025-26. Rule 4 of `RECOUNT_RULES.md` would count it as weak. I go by the season in the file, as rule 5 does. The team has no foreign hometown.
- A 2025-26 page was found for 635 of the 646 lists, and those are the ones that were read again. One of them, women's beach volleyball at Nebraska, may show the 2026-27 team (section 18). One more, women's tennis at Post, is among the 13 lists in doubt at the end of this section. `tables/recount_changes.csv` is from this build, so it does not add up to the table in section 16.
- 38 listings that were probably not student-athletes were taken out of the roster file. The Georgia Tech list is one athlete shorter, and women's cross country at Miles is gone, with 11 athletes. That makes 50 fewer places on the lists, 508,135.
- The list for women's cross country at Miles came from a web archive copy that shows the 2023 team, so the roster file no longer has it. That leaves 19,441 teams. This one was not over on the hometown count. The tables on version 2.1.2 still have it.
- 11,356 hometowns are unknown, against 11,407, and 132 teams have none known, against 134. In men's basketball at Central Connecticut State the label "Last School" stood in front of all 16 hometowns, so by the second rule of section 17 all 16 counted as unknown. The label is gone now. One of the 16 is abroad, and the team is not over. With every unknown hometown counted as foreign there are 4,380 teams over, against 4,384.
- 1,175 lists are weak, against 1,173. The six ski lists of section 20 are new among them, and two of the six are over on the hometown count. Georgia Tech softball and three other lists are no longer weak. Two of these are men's basketball at Central Connecticut State and men's fencing at Detroit Mercy. The roster file now has the men and the women of Air Force as two lists, so the usual list in fencing is shorter. Without the weak lists there are 3,500 teams over of 18,266, by 15,083 places.
- Except for Georgia Tech softball, the roster file now has the season labels of sections 18 and 19 itself, so `count.py` no longer sets any.
- The season is not confirmed for 24 lists. 16 of them probably show the 2026-27 team: eight of the ten lists other than Georgia Tech softball for which no 2025-26 page was found, seven of 11 basketball lists, and men's tennis at Millersville. Women's rugby at Lander probably shows the 2024-25 team.
- Eleven lists whose link names no season come entirely from web archive copies saved between 28 July and 31 August 2025. A site could still show the 2024-25 team then. On two of the eleven the athletes are in the same classes as on the school's track lists. The release notes of the roster file name the other nine, with 377 athletes. They are football at Clemson and Marshall, men's soccer at Old Dominion, women's soccer at Gonzaga, women's soccer and both cross country teams at Illinois Springfield, and women's rugby and cross country at LIU. Nothing on file settles their season. They count as 2025-26, and `season_shown_by` has "archive copy" for them. Women's rugby at LIU is over on the hometown count, by four places. On eight more lists 31 athletes come from such a copy. None of the 31 has a foreign hometown, and none of the eight teams is over.
- The same notes name three lists that have the season in the link and do not fit the school's 2026-27 page. In women's cross country at Tuskegee seven athletes are on both. The five whose class can be compared are all in the same class, as if the list were from 2026-27 or the later page were a copy of it. In women's tennis at Post and at Salem (WV) four athletes at each school can be compared. At each, three of the four are two classes higher on the later page, as if the list were from 2024-25. The three count as 2025-26. The two tennis teams are over on the hometown count, by five and six places.
- They also name baseball at West Virginia. Of the 17 players with statistics for 2025-26 ten are on the list, and none of the six seniors and graduate students who do not pitch has any. It counts as 2025-26 too, and it is not over on the hometown count.
- That makes 13 lists that count as 2025-26 although their season is in doubt. Three of the 13 are over on the hometown count. The team table now has the reason for each in `season_in_doubt`.
- The second table of the report has a new row, added after the results were known. It leaves out the weak lists, the 571 lists with the weakest evidence and the 13 in doubt. 66 of these 584 are weak too, so it has 518 fewer teams than the row above it. Then 3,309 of 17,748 teams are over on the hometown count, by 14,302 places. The share is 19%, as with all lists.
- There may be more such lists. The release notes have three tests, and the numbers in the next bullets are for all lists of the roster file. In the first test the dataset session compared lists of golf, tennis, women's basketball, women's cross country and track, and women's rugby with the schools' 2026-27 pages that it had on file. It compared the track lists with the cross country page. The roster file has 6,775 lists with a season in these sports. 5,207 of them, 1,257 in track, had three or more athletes to compare. On 5,180 of these the athletes who are a class higher there outnumber those in the same class, and also those two classes higher, as they should. An athlete in the same class counts as a class higher if only the later page has a redshirt mark, and so does an athlete two classes higher if only the list has one. Without these two rules it would be 5,150. The test does not read classes written as 2nd, 3rd or 4th. With those, 5,354 lists could be compared, and three more would not fit: women's cross country at Central State and women's indoor and outdoor track at Pittsburg State. None of the three is over on the hometown count.
- The other 27 include the three lists above. The dataset session takes most of the 27 as right, because 84 of their 109 entries for seniors and graduate students are gone from the later pages, and 141 of the 170 entries for first-year athletes there (108 athletes) are not on the lists. For the 14 track lists among the 27 the seniors say little, because 40 of the 84 were not on the school's 2025-26 cross country list either. All this speaks against the 2026-27 team, but not against the 2024-25 team. On five of the other 24 lists the largest group is two classes higher: women's cross country at McKendree, women's indoor and outdoor track at Metro State Denver, men's golf at West Virginia State and women's golf at Savannah State. None of the five is over on the hometown count. By the dataset session's records the list at Savannah State has the names of the school's 2025-26 page, so only its classes are off. At McKendree six of the eight athletes have the same class on the school's track lists, and at Metro State Denver seven of 11 on its cross country list. For West Virginia State only the link shows the season, so that list is about as doubtful as the two in tennis. Women's cross country at Lake Erie is over, by one place. Five of its six athletes who can be compared are in the same class, as at Tuskegee, but eight of the ten first-year athletes on the later page are not on the list. I count only the three as in doubt, because the release notes name them. Seven of the other 24 are over on the hometown count.
- The second test uses the statistics for 2025-26 that the project read from the schools' pages on 13 August 2026, in baseball, field hockey, football, lacrosse, soccer, softball, volleyball and water polo. It takes the statistics page that goes with the list's own link, so a list whose link names the wrong season would pass. None of these links names another season. 6,175 lists with a season have six or more players to compare. On 6,114 of them at least 80% of the players are on the list. On 45 of the other 61 at most five athletes have no statistics, so the school's page had probably lost players. On 14 of the last 16 both first-year athletes and seniors or graduate students have statistics. The other two are softball at Butler, where the release notes say that the numbers of the seniors were probably not read, and baseball at West Virginia.
- The other 8,189 lists with a season are in neither test. Most of them are in track, men's cross country, men's basketball and swimming. For these the release notes use a random sample of 389 lists, up to three for each sport, gender and division. On 22 December programs compared 387 of them with the schools' 2025-26 pages. They found no such page for women's cross country at Miles and for women's bowling at Florida A&M. Four profile pages at Florida A&M still showed the 2025-26 team, with the same ten athletes as the list. 229 lists of the sample are in neither test, and two of these were wrong in version 2.1.2. Women's stunt at Buena Vista had the 2026-27 team. Its link named no season. All such lists without other evidence were among the 646 collected again, except 11 in basketball whose season is not confirmed, so I do not count it here. The list at Miles had the 2023 team, and it does count. With each list weighted by the size of its group, that gives an upper limit of about 5% with 95% confidence, or about 410 lists. With both lists it would also be about 5%. This takes 39 of the 129 groups, with 1,228 of the 8,189 lists, to be like the others, because the sample has no such list from them.
- Without the seven schools that the study leaves out, 5,169 lists are in the first test and 6,128 in the second. No list is in both. That makes 11,297 of the 19,441 lists, and 8,120 are in neither test. The season of the other 24 is not confirmed. The 27 and the 61 lists that did not fit are all in the study, 88 together. Four of them are among the 13 in doubt, and 22 of the other 84 are over on the hometown count.
- Claude Code checked the three tests with separate code. For the first test and the sample that code starts from the dataset session's counts for each list, so it checks the sums and not the comparison of names. Another agent matched the names of the first test again on the saved pages. It has 5,203 lists with three or more athletes, and the same 27 do not fit. For the second test the code reads the statistics again. It has 6,176 lists, because it keeps women's water polo at UC Merced, whose statistics are from spring 2025, and it finds at least 80% of the players on 6,111 of them.
- 321 of the 635 lists that were read again are in the first test. For 71 others the saved pages allow the same comparison, if pages called 2027 count too, and in soccer 2026. On 68 of the 71 most of the athletes who can be compared are a class higher on the later page. The other three are men's volleyball at BYU and men's indoor and outdoor track at Virginia Tech. At BYU all 12 athletes who can be compared are in the same class, and seven of the 12 first-year athletes on the later page are on the list. But the four seniors of the list are gone from that page, and the other five first-year athletes are new. At Virginia Tech 12 of 19 athletes are in the same class. 13 of the 14 first-year athletes on the later page are not on the two lists. I take all three as right. The report does not count the 71 as compared, so its 88 lists that did not fit leave these three out. Both teams at Virginia Tech are over on the hometown count, by three places each.

In `count.py` the division fixes of sections 2 and 5 and the two links of section 8 now apply only to version 2.1.2, because the roster file has them itself. No table changes with that. The SHA-256 of `count.py` is `4e53b7adc0e4f8b83d648a9e8a6860dbedbe21ffe8ec86151a262160b652d38a`.

Effect: hometown count from 15,369 to 15,368 places, matched count from 4,141 to 4,140 places. The number of teams goes from 19,442 to 19,441.

## 22. The copy in this repository, 24 December 2026

The build of section 21 was released as version 2.1.3 the same day. Run the count on that version. `RULES.md` names version 2.1.2, the input of the first count, but the versions before 2.1.3 will be taken down.

The code here writes the tables that the report uses, with the same numbers as the code of section 21. Three of them look different. `tables/facts.csv` has one line fewer (the 175 lists from other files), and two of its figures differ in their last decimals. `tables/power68_by_school.csv` has only the hometown count, because the matched count cannot say which teams are over. That file and `tables/excluded_schools.csv` now say in every row what they count.

These are the main differences from my working files:

- `place_fixes.csv` has the SHA-256 of each hometown text in place of the text, because 443 of the 466 texts are the hometown of one athlete. It no longer has ten texts that are not in version 2.1.3, and it has one that was in `places.csv`. The SHA-256 in section 15 is that of the file with the texts. `places.py` looks up the hash, and some of its test cases have other hometowns now.
- `count.py` no longer has the option that read the corrected build, and it uses `ncaa_demographics.csv` if no other file is named. Its SHA-256 is `ca142b2101c677903952cb3b559ba53a9ce622643e6efcfd0244b04755a86356`.
- On version 2.1.2 the code here gives 3,614 teams and 15,270 places, and 1,752 teams and 4,116 places on the matched count. Section 17 has the figures with the longer `place_fixes.csv`.
- Of the tables on version 2.1.2, only the three that `check_report.py` needs are here, without their columns for listings. Four rows of `version-2.1.2/power68.csv` and three of `version-2.1.2/summary.csv` came from the corrected build, so nobody else can compute them again.
- These are not here: the script that chose the 174 corrected lists, the one that wrote `tables/recount_changes.csv`, the numbers typed from the Breaking Strides page for section 7, the NCAA's spreadsheet (`README.md` has its address), and `to_collect.csv`, which `RECOUNT_RULES.md` names. The 646 lists in that file are the rows `read again` and `no 2025-26 page found` of `tables/recount_changes.csv`. For the 30 teams of section 13 only `page_check.csv` is here.
- `check_report.py`, `build.sh` and `ncaa_file.py` were changed to run with the files that are here, and the chart now says which groups it shows.

Effect: none on either estimate.

## Results before and after

Sections 5, 9 and 20 widened what counts as a weak list, and section 10 changed the shares behind the matched count. In the recount fewer lists are weak because the roster file confirms more seasons. The last column is the count in the report.

| Scenario | First count | After sections 1 and 2 | After section 5 | Before the recount | After section 19 | After section 21 |
|---|---:|---:|---:|---:|---:|---:|
| Teams counted | 19,548 | 19,450 | 19,443 | 19,442 | 19,442 | 19,441 |
| Hometown count | 3,564 | 3,573 | 3,615 | 3,615 | 3,621 | 3,621 |
| Every unknown hometown is foreign | 4,406 | 4,414 | 4,401 | 4,400 | 4,384 | 4,380 |
| Weak lists left out | 3,434 | 3,439 | 3,483 | 2,884 | 3,501 | 3,500 |
| Indoor track left out | 3,400 | 3,408 | 3,449 | 3,449 | 3,455 | 3,455 |
| 50% are exempt | 1,670 | 1,674 | 1,699 | 1,700 | 1,710 | 1,710 |
| Matched count | 1,812 | 1,795 | 1,794 | 1,753 | 1,757 | 1,757 |
