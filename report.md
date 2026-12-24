# How many 2025-26 NCAA teams would have been over a 20% cap on international athletes? A count based on hometowns

Dharit Shah, independent researcher. Version 1.0, 24 December 2026.

The Protect College Sports Act, passed by Congress on 20 December 2026, would cap international athletes at 20% of each varsity team, or at one on a team of fewer than 10, from 1 July 2029. At 11:30 a.m. New York time on 24 December the [public record](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s4668.xml) showed no signature and no law number. I applied the cap to the hometowns on 2025-26 rosters for 19,441 NCAA teams in all three divisions. For 24 of the rosters the season is not confirmed, and for at least 13 more it is in doubt.

The bill goes by nationality and permanent residence, which rosters do not show, so I made two estimates. One puts about 3,600 of those teams over the cap and the other about 1,750, or 19% and 9%. I cannot tell which is closer, and the true number could be above or below both. The cap is not in force, so no team is over it today.

- The hometown count treats every athlete with a foreign hometown as international. On this count 3,621 teams would have been over, by 15,368 roster places. That is 3% of the 508,135 places on the lists. The figure does not forecast how many athletes would lose a place, and an athlete on two teams can count twice.
- The matched count treats about half of those athletes (45% in Division I, 63% in Division II, 46% in Division III), picked at random, as US nationals or green-card holders, so that the international share in nearly every division, sport and gender equals the one schools reported to the NCAA for 2025-26. On average 1,757 teams would have been over, by 4,140 places (0.8%). It cannot say which teams. I made it one of the two estimates after seeing the first results.

## What the count cannot show

- Hometown is not citizenship. The hometown count includes US citizens and green-card holders who list a home abroad, and misses international athletes who list a US home. The NCAA shares behind the matched count may miss some.
- The matched count gives every athlete with a foreign hometown in the same division, sport and gender the same chance of being international, whatever their team. The NCAA's shares do not say which teams the international ones are on. If an athlete on a team over the limit on the hometown count had twice the odds of one on any other team, the matched count would be about 1,930 teams, with three times the odds 2,030, and with half the odds 1,600.
- The cap would start four seasons after these rosters. Most of these athletes will have left by then.
- The bill does not define "official roster" or say when to count it, whether redshirts count, or whether cross country, indoor track and outdoor track are one team or three. I used the lists on school sites and counted three.
- My roster file has 19,595 teams in 28 sports, 154 at the seven schools I left out (see The bill) and 134 at nine provisional members. The NCAA's [participation file](https://www.ncaa.org/what-we-do/research/sport-sponsorship-and-participation-data/) leaves the 134 out and adds up to 20,007 men's and women's teams in the same sports for 2025-26, so about 550 are missing. At the rates of their divisions and sports they would add about 120 teams to the hometown count and 60 to the matched count. My file has 7% fewer athletes than schools reported to the NCAA. If the lists were on average as long as the squads they reported, with only US athletes added, about 130 fewer teams would be over on the hometown count, because a longer list has a higher limit. Rifle, women's flag football, men's rowing, squash and sailing are not in the file.
- 11,356 hometowns (2%) are unknown (blank or unclear). They count as not foreign, also on 132 teams with none known.
- On the hometown count 803 teams would have been over by one athlete and 1,087 more were exactly at their limit. One misread hometown can change these results, and for about 350 so can one US athlete more or fewer.
- 1,175 lists are weak. For 24 of these the season is not confirmed, and 16 of them probably show the 2026-27 team and one the 2024-25 team. The other 1,151 have 20% or more unknown hometowns, are very short, mix men and women, or show one skiing discipline (six).
- 2,400 lists have links that name no season, and 669 of them are for teams over on the hometown count. `team_table.csv` says what else shows it, if anything does. For 571 it is my project records, later checks or a file saved in April 2026, and a few may be wrong. Besides the 24 and the 571, the season of at least 13 lists is in doubt, and three of these teams are over on the hometown count. Nine of the 13 are web archive copies from July and August 2025, when a site could still show the 2024-25 team. The other four are among 88 lists that did not fit when about 11,300 were compared with the school's 2026-27 page or its 2025-26 statistics. I take the other 84, 22 of them over, as 2025-26 too, though 60 of them lack more than a fifth of the players who have 2025-26 statistics (section 21 of `AMENDMENTS.md` says why). A random sample has 229 of the 8,100 lists in neither comparison. Two of the 229 were from another season and have since been replaced or taken out. That puts the share of such lists at no more than about 5%, or 400 lists (95% confidence).

## Results

| Division | Teams | Teams over, hometown count | Places over, hometown count | Teams over, matched count | Places over, matched count |
|:----------------------------------------|--------:|----------------:|----------------:|----------------:|----------------:|
| Division I | 6,781 | 2,208 (33%) | 8,819 | 1,184 (17%) | 2,858 |
| Division II | 4,706 | 999 (21%) | 4,948 | 379 (8%) | 777 |
| Division III | 7,954 | 414 (5%) | 1,601 | 194 (2%) | 505 |
| All | 19,441 | 3,621 (19%) | 15,368 | 1,757 (9%) | 4,140 |
| All, on version 2.1.2 with 174 corrected lists | 19,442 | 3,615 (19%) | 15,274 | 1,753 (9%) | 4,119 |

The count uses version 2.1.3 of my roster file. Version 2.1.2 is the one before it, and the last row is the count before lists were read again on 23 December. Division is the level the team plays at and can differ within a school, mostly in ice hockey. The NCAA's shares go by the school's division. Places over adds up the athletes above each team's limit.

In the next table exempt means a US national or green-card holder with no money from a foreign Olympic or Paralympic committee. The matched count and the exempt and split rows are rounded averages over all possible picks. If all or none of each team's athletes with foreign hometowns were exempt, the matched count would be 1,856 teams and 7,732 places.

| Hometown count with this change | Teams over | Places over |
|:--------------------------------------------------------------------------|---------------------------:|----------------------------------:|
| Every unknown hometown is foreign | 4,380 (23%) | 21,324 |
| Unknown hometowns split like known ones, by division, sport and gender | 3,699 (19%) | 15,712 |
| Weak lists left out | 3,500 of 18,266 (19%) | 15,083 |
| Weak lists, the 571 and the 13 lists in doubt left out | 3,309 of 17,748 (19%) | 14,302 |
| Indoor track left out, because it repeats the outdoor list | 3,455 of 17,811 (19%) | 14,665 |
| Cross country, indoor and outdoor track counted as one team | 3,264 of 16,114 (20%) | 14,131 |
| 10%, 20%, 30% or 50% of those with foreign hometowns are exempt | 3,304, 2,958, 2,577 or 1,710 | 12,729, 10,228, 7,899 or 3,930 |

Of the teams over on the hometown count, 64% play tennis, golf, soccer or basketball. In football one of 654 teams would have been over, and in wrestling none. In Division II men's tennis, 123 of 127 teams would have been over on the hometown count, and about 88 on the matched count. On the hometown count, 818 of 1,079 schools (76%) had at least one team that would have been over. On the matched count it is about three schools in five.

![Groups with at least 100 teams and 10% over on the hometown count. Ten more that size are under 10%.](chart.png)

## The NCAA's figures

The NCAA has said that 2% of this year's Division I athletes would be above the limits if the cap applied now, [according to the Associated Press](https://sports.yahoo.com/college-sports/articles/proposed-20-cap-international-players-224445520.html). I found no explanation of it. For 2025-26 the hometown count has 4.8% of Division I places over. The matched count has 1.6%, or 2.7% if it counts all or none of a team's foreign hometowns. It uses NCAA shares, so it cannot test the 2%. I count an athlete on two teams twice, and the NCAA may not.

The NCAA has published at least three counts of international athletes, and they differ. Schools' yearly figures, which the matched count uses, go by citizenship and visa status, as the [NCAA's spreadsheet (Excel)](https://ncaaorg.s3.amazonaws.com/research/demographics/data/RES_DemographicsSpreadsheetSport.xlsx) says. A [2023 NCAA report (PDF)](https://web.archive.org/web/20250201145944/https://ncaaorg.s3.amazonaws.com/research/demographics/2023RES_ISATrendsDivSprt.pdf) goes by home address or earlier schooling abroad, and covers first-year Division I and II athletes who had not transferred. For 2021-22 it has 12.8% international in Division I and 7.4% in Division II, when the yearly figures, added up over sports, had 7.2% and 6.1%. It says the gap may come from who is covered (mostly scholarship athletes in Division I) or from the yearly form, which lists international beside the races, so whoever fills it in may pick a race instead. The third is an [NCAA article of March 2025](https://www.ncaa.org/news/march-basketball/media-center-march-madness-across-the-world-ncaa-basketballs-global-impact/) with 1,838 international players in Division I basketball in 2024-25, and the yearly figures have 992. It does not say who counts as international. It names nations, so it may go by home country, as my hometown count does (2,052 in 2025-26). If so, both can be right only if nearly half of those players are US nationals or green-card holders. I do not know why 1,838 and 992 differ.

For 2025-26 the yearly figures have 6.7% in Division I and 3.5% in Division II. (The NCAA's Division I sheet ends with 72 rows repeated from another sheet, which I left out. With them it has 6.6%.) On the rosters counted here 12.5% and 9.3% of places have a foreign hometown. I do not know why the Division II share fell from 6.1% to 3.5%. "Two or more races" rose there from 4.8% to 9.5%. If the yearly figures miss international athletes in any division, the matched count is too low. With the 2024-25 figures it would be 1,798 teams (474 in Division II), and with the 2022-23 figures 2,116.

## Other counts

As of 23 December 2026 I know of two other counts that cover all three divisions in more than one sport. [RosterWise](https://rosterwise.app/blog/international-athletes-by-college-sport/) gives rounded shares of teams above 20% in seven sports on 2025-26 rosters, and its totals take in some NAIA and junior college teams. [MikkelGolf](https://mikkelgolf.substack.com/p/one-international-player-team-usa) covers golf and tennis. I found none that covers all 28 sports in my file.

| Published count, 2026-27 unless noted | Their figure | Hometown count here |
|:------------------------------------------|:------------------------------------------|:------------------------------------------|
| [Breaking Strides](https://breakingstrides.com/stories/the-2029-cliff), 68 schools | 552 teams, 2,197 places | 513 of 1,295 teams, 1,897 places |
| RosterWise, [men's volleyball](https://rosterwise.app/blog/international-athlete-cap-college-volleyball/), 2025-26 | D1 a third, D2 23%, D3 6% (rounded) | D1 37%, D2 24%, D3 6% |
| [Read The Field](https://readthefield.com/articles/team-usa-act-college-soccer), men's soccer | D1 146 of 210, D2 135 of 199, D3 56 of 399 | D1 153 of 212, D2 146 of 199, D3 62 of 403 |
| Read The Field, women's soccer | D1 69 of 344, D2 40 of 256, D3 3 of 411 | D1 64 of 344, D2 50 of 256, D3 4 of 412 |
| Former coach, D1 golf, in [EssentiallySports](https://www.essentiallysports.com/golf-news-major-shake-up-looms-for-u-s-college-golf-as-house-approves-controversial-international-player-limit/) | men 159 of 295, women 186 of 268 | men 163 of 305, women 180 of 282 |
| MikkelGolf, men's golf | D2 67 of 149, D3 26 of 197 | D2 99 of 194, D3 33 of 275 |
| MikkelGolf, women's golf | D2 67 of 154, D3 15 of 182 | D2 72 of 180, D3 16 of 227 |
| MikkelGolf, men's tennis | D2 65 of 65, D3 61 of 145 | D2 124 of 128, D3 102 of 291 |
| MikkelGolf, women's tennis | D2 76 of 84, D3 23 of 158 | D2 149 of 175, D3 45 of 300 |
| [Daily Faceoff](https://www.dailyfaceoff.com/news/how-protect-college-sports-act-international-cap-would-impact-all-107-ncaa-hockey-teams-pcs), hockey, my tally of its list | D1 men 58 of 62, top-level women 40 of 45 | D1 men 58 of 63, top-level women 37 of 45 |
| [The Hockey News](https://sports.yahoo.com/articles/us-bill-could-devastate-ncaa-014049181.html), hockey, 2025-26 | top-level women 37 of 45 | top-level women 37 of 45 |
| [Academy of Fencing Masters](https://academyoffencingmasters.com/blog/the-20-cap-what-congresss-college-sports-bill-could-mean-for-american-fencers/), fencing | all divisions 30 of 81 | all divisions 23 of 73 |

Most of these go by listed hometown (`published.csv` says which). My column keeps seven schools that the results above leave out (see The bill), as most of these counts seem to, so it differs from the team table. RosterWise also has shares by division for baseball, lacrosse, rowing, soccer and women's volleyball, the last two on 2026-27 rosters. All are within four points of mine (`comparison.csv`). The coach's informal review reached me third-hand, through [AmateurGolf](https://www.amateurgolf.com/golf-tournament-news/college-golf-international-player-cap-protect-college-sports-act), with no rule stated. MikkelGolf also charts 159 men's teams as over, so the two may overlap. It has about half the D2 and D3 tennis teams. Its D1 figures, left out here, use another rule.

For the 68 schools of the ACC, Big Ten, Big 12 and SEC I counted track once, as Breaking Strides does. Its rule is the same, and my count is 39 teams and 300 places lower. I traced the gap only on version 2.1.2, where it was 43 teams and 333 places. Blank hometowns, teams missing from my file and the shares by sport on its chart, which is a season newer, would explain about 37 teams and 133 places. I could not trace the rest.

## The bill

This section is my reading of the text and is not legal advice. The cap is in section 128 of [S. 4668](https://www.govinfo.gov/content/pkg/BILLS-119s4668eah/html/BILLS-119s4668eah.htm), as the House amended it and the Senate accepted it. A team with 10 or more athletes could have at most 20% international athletes, and a team with fewer than 10 could have one. A team of 14 could have two, because three would be 21%.

International means an athlete who is not a US national or a lawful permanent resident (green-card holder), or anyone, US nationals included, who has received a salary, scholarship or other financial help tied to athletic participation from a foreign Olympic or Paralympic committee. Athletes already enrolled are not exempt. Section 125(e) of the [Senate text](https://www.govinfo.gov/content/pkg/BILLS-119s4668es/html/BILLS-119s4668es.htm), unchanged by the House, leaves para athletes without an athletic scholarship out of "any roster cap", without saying if this cap is one.

The cap would be a condition of taking part in federal student aid. Schools would also report each team's international share to the Education Department every year. The bill sets no separate penalty, but a school that broke either rule could [be fined or lose that aid](https://www.law.cornell.edu/uscode/text/20/1094). The cap names no division and also covers schools outside the NCAA.

I left out seven schools with 154 teams, 17 of them over on the hometown count, 15 at Simon Fraser and two at Hillsdale. The cap would not reach six of the seven. [Hillsdale](https://catalog.hillsdale.edu/node/780) and [Grove City](https://gcc.edu/Home/Admissions-Financial-Aid/Financial-Aid-Scholarships/Statement-on-Federal-Funding) say they take no federal student aid, and the Army, Navy, Air Force and Coast Guard academies [are not eligible](https://nces.ed.gov/ipeds/pdf/IPEDS-Spring-2024-25-memo.pdf). Simon Fraser (Canada) [leaves the NCAA](https://www.sfu.ca/sfunews/media/media-releases/2026/06/simon-fraser-university-becomes-u-sports--59th-member-university.html) in 2027.

## Data and corrections

The count uses version 2.1.3 of my [2025-26 roster file](https://huggingface.co/datasets/dharits3/ncaa-college-athlete-rosters-2025-26), released on 24 December 2026. The file alone does not give exactly these numbers, because the code also uses corrected readings of 466 hometown texts. In version 2.1.2 about 480 lists are a season newer. On 23 December I approved reading 646 lists again whose season was wrong or not confirmed. Claude Code, an AI tool, found a 2025-26 page for 635 of them, but the season of two is still open. The new lists moved 18 teams over the cap on the hometown count and 12 the other way. Version 2.1.3 also has 175 lists from other files of mine. The code and tables come with this report. The team table goes by listed hometown, not citizenship.

I had seen earlier counts of the same teams before I wrote the counting rules. The rules listed the matched count as exploratory, with the NCAA's 2024-25 shares. After seeing the results I made it one of the two estimates, with the 2025-26 shares. Corrections after the first count under those rules moved the hometown count from 3,564 to the 3,615 in the table. Two rows of the second table (unknown hometowns split, track as one team), the all-or-none figures, the matched count with the 2022-23 shares and three of the five reasons for a weak list were also added after the first count. The figures for uneven odds, missing teams, longer lists, one US athlete more or fewer and less certain seasons came last, on 24 December. That day I also moved to the roster file as released. My recount rules ask for an earlier build, with one more place over.

I used Claude Code to write the code, run the checks and draft this report. On 23 December one of its agents sent school sites at least 2,286 requests for the roster pages of at least 977 teams before Claude Code stopped it. I had ruled that out, but Claude Code had not told the agent. Those pages helped to pick the golf and tennis lists that were read again, and they are the evidence for the season of 140 others.

At my request Claude Code, which had seen the study's numbers, compared 30 teams at the limit or one over it with their roster pages, ten from each division and no weak lists. All 30 had the same counts, one of them on a web archive copy. With ten teams per division this is still consistent with errors in about one such team in eight. None of the 30 is one of the 635 lists read again. I have yet to recheck any by hand.

An athlete, a parent or guardian, or a school can ask for a hometown to be corrected or a listing removed. The address is on the file's [correction page](https://huggingface.co/datasets/dharits3/ncaa-college-athlete-rosters-2025-26/blob/main/OPT_OUT.md). Use it for an error in this count too, and I will correct both. Questions can go to the same address. The report, code and tables are at <https://github.com/Dharit13/ncaa-international-cap-2025-26>. The code is under the MIT licence and the rest, except other people's numbers, is under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Please cite it with my name, the title, version 1.0 and that address. I had no funding for this work and have no competing interests.
