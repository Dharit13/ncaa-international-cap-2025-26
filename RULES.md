# Counting rules for the athlete-cap study

Written 23 December 2026, before the final count was run.

## This is not a blind test

Earlier runs had already counted teams over the cap: 3,557 of 19,847 on the private build with its `analysis_origin` column, 3,715 with its `origin` column, and 3,787 of 19,603 on a public copy. While choosing the input I also counted 3,781 of 19,603 on the public v2.1.2 file with its own `origin` column. I knew these numbers when I wrote the rules. The place reader below was built from place names, and no team count had been run with it when this file was written.

## What the bill says

| Item | Text or fact | Source |
|---|---|---|
| Bill | S. 4668, Protect College Sports Act of 2026, section 128 as replaced by House amendment 3 | [House amendment, 15 December 2026](https://www.govinfo.gov/content/pkg/BILLS-119s4668eah/html/BILLS-119s4668eah.htm) |
| Cap | "no more than 20 percent of the student athletes on the official roster of such varsity sports team are international student athletes" | same |
| Small teams | "in the case of such a varsity sports team with fewer than 10 student athletes, no more than 1 international student athlete is on such roster" | same |
| International | A student on a varsity team who "is not a United States national or an alien lawfully admitted for permanent residency", or who is receiving or has received money tied to athletic participation from a foreign Olympic or Paralympic committee | same |
| Team | "an entity composed of an individual or group of individuals enrolled at an institution that is organized by such institution for the purpose of participation in intercollegiate athletic competitions" | same |
| Roster | "official roster" is not defined, and no counting date is given | same |
| Schools covered | The cap is added to section 487(a) of the Higher Education Act, the agreement schools sign to take part in federal student aid. It names no division. | same, and [20 U.S.C. 1094](https://www.law.cornell.edu/uscode/text/20/1094) |
| Start | 1 July 2029, for academic year 2029-2030 and later | same |
| Status | The Senate agreed to the House amendments on 20 December 2026, 71 to 27, without changing them. The record, updated 22 December, shows no signature and no law number. | [GovInfo bill status](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s4668.xml) |

All pages were read on 23 December 2026. An enrolled copy was not on GovInfo that day, so the House amendment is the text used. The Senate's earlier version of section 128 had a policy statement and no number.

The bill text matches the rule we were asked to count.

## Counting rule

- A team is one school, sport and gender in the 2025-26 file.
- With 10 or more listed athletes, the limit is 20% of the list, rounded down. A list of 14 allows 2. With 9 or fewer, the limit is 1.
- A team is over if its international count is above the limit. Places over is the count minus the limit.
- "International" here means a hometown outside the United States. The bill uses nationality and permanent residence, which rosters do not show. Puerto Rico, Guam, American Samoa, the Northern Mariana Islands and the US Virgin Islands count as US.

## Input

The main input is the public file, version 2.1.2 (22 December 2026): `ncaa_all_sports_rosters_2025-26_enriched.csv`, 513,588 listings, 19,603 teams. Anyone can rerun the count on it. The private build has more teams and better dated evidence, but it cannot be shared, so it is reported as a sensitivity.

Neither origin column is used as it stands:

- The public `origin` column calls 43,835 listings international. Some are US athletes whose text ends in a class year, a state abbreviation or a major, such as "Fr.", "Tex." or "Jr. R/R".
- The private `analysis_origin` column sets aside real foreign hometowns such as "Trinidad & Tobago" and "Sask." as unknown.

`places.py` therefore reads the hometown again for listings the public file calls international or unknown. It works backwards through the text and stops at the first name found in `places.csv`. Of the 43,835, it reads 40,121 as foreign, 1,623 as US and 2,091 as unclear. Listings the public file calls domestic stay domestic. Unclear and blank hometowns are unknown.

## Exclusions from the main count

- Simon Fraser: a Canadian university that leaves the NCAA for U SPORTS in 2027, before the cap starts.
- Hillsdale and Grove City: both say they do not accept federal student aid ([Hillsdale](https://catalog.hillsdale.edu/node/780), [Grove City](https://gcc.edu/Home/Admissions-Financial-Aid/Financial-Aid-Scholarships/Statement-on-Federal-Funding)).

Their teams are reported separately. I did not check every other school's federal aid status.

## Scenarios, fixed in advance

1. Main: known foreign hometowns only.
2. Unknown origins counted as international.
3. Weak lists removed. A list is weak if at least 20% of its origins are unknown, or if it is shorter than half the median list for the same sport, gender and division.
4. Indoor track left out, because the same athletes often appear on the indoor and outdoor lists.
5. Exempt shares of 0, 10, 20, 30 and 50%: each athlete with a foreign hometown is a US national or permanent resident with that probability, independently. The expected number of teams is computed exactly from the binomial distribution, so there is no random seed.
6. The public `origin` column unchanged, and the private build with each of its origin columns.
7. Exploratory: exempt share set so that each division, sport and gender matches the international share in the NCAA's own demographics file (2024-25 season).

## Division

The `division` column follows the NCAA's sponsor list for each sport, so it is the level the team plays at. Thirty-three schools carry more than one label. Men's hockey has 62 D1 teams, including schools that are D2 or D3 in other sports.

## Limits known before the count

- Hometown is not citizenship. Green-card holders and dual citizens with foreign hometowns are overcounted. Non-citizens who list a US hometown are missed.
- Athletes funded by a foreign Olympic or Paralympic committee cannot be seen.
- The lists are for 2025-26. The cap would start four seasons later, with different athletes and roster sizes.
- The file has 28 sports. Rifle is not in it, and some sponsored teams are missing from it.
- Men and women are counted as separate teams, including in sports where they compete together.
